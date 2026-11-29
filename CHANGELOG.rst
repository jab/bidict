.. Forward declarations for all the custom interpreted text roles that
   Sphinx defines and that are used below. This helps Sphinx-unaware tools
   (e.g. rst2html, PyPI's and GitHub's renderers, etc.).
.. role:: doc
.. role:: ref


Changelog
=========

.. image:: https://img.shields.io/badge/GitHub-sponsor-ff69b4
  :target: https://github.com/sponsors/jab
  :alt: Sponsor


:sup:`If you or your organization depends on bidict,
please consider sponsoring bidict on GitHub.`


.. tip::
   Watch `bidict releases on GitHub <https://github.com/jab/bidict/releases>`__
   to be notified when new versions of bidict are published.
   Click the "Watch" dropdown, choose "Custom", and then choose "Releases".


0.25.0 (not yet released)
-------------------------

- Calling ``__init__()`` again on an existing bidict now raises :class:`TypeError`.
  It used to leave the bidict's inverse and some of its views reflecting its old items
  (its ``inverse`` attribute too, since 0.22.0, once accessed),
  and changed even an immutable bidict, whose hash could then go stale.
  To replace a mutable bidict's items,
  call :meth:`~bidict.MutableBidict.clear` and then :meth:`~bidict.MutableBidict.update`.
  :issue:`426`

- For a custom bidict whose ``__init__()`` doesn't call ``super().__init__()``,
  or one made with ``__new__()`` and set up by hand,
  :attr:`~bidict.BidictBase.inverse` and the methods that use it
  (such as :meth:`~bidict.BidictBase.values` and :meth:`~bidict.BidictBase.copy`)
  now raise :class:`AttributeError`.
  :issue:`426`

- Fix a bug where
  :meth:`~bidict.MutableBidict.update`,
  :meth:`~bidict.MutableBidict.putall`, and
  :meth:`~bidict.MutableBidict.forceupdate`,
  when passed more items than the bidict contained,
  disturbed live iterators over it,
  even if they changed no keys.
  An iterator over a non-ordered bidict could silently stop early
  (or, if created by :func:`reversed`, repeat keys or crash the interpreter),
  and one over an :class:`~bidict.OrderedBidict` raised :class:`RuntimeError`.
  :issue:`413`

- Fix a bug where a :class:`BaseException` that is not an :class:`Exception`
  (e.g. :class:`KeyboardInterrupt`)
  raised part-way through a write or removal
  skipped rollback,
  which could leave the bidict partially updated,
  or its two backing mappings out of sync.
  :issue:`413`

- Fix a bug on Python 3.12+ where a mapping-like object
  whose ``keys()`` method is provided by ``__getattr__``
  (as with many proxy objects)
  was treated as an iterable of items rather than as a mapping,
  which could silently produce the wrong items.
  As with :class:`dict`,
  any argument with a ``keys`` attribute is now treated as a mapping.
  :issue:`413`

- Iterators over an ordered bidict's
  ``keys()``, ``values()``, and ``items()`` views
  now raise :class:`RuntimeError`
  when the bidict is changed after the iterator is created,
  even before it is first advanced,
  as :class:`~collections.OrderedDict`'s do.
  :issue:`408`

- Iterators over the ``keys()`` and ``items()`` views
  of a custom bidict not backed by :class:`dict`\s
  now detect a change in size made before they're first advanced,
  as a :class:`dict` view's do,
  if the backing mapping's own iterators detect such changes
  (as e.g. a :class:`~collections.UserDict`'s do).
  :issue:`420`

- Fix a bug where iterating over an ordered bidict (or its inverse)
  while one of its keys was replaced in place,
  e.g. by a :meth:`~bidict.MutableBidict.forceput` whose value was already contained,
  or, for the inverse, by changing a value,
  could silently repeat or skip keys
  rather than raise :class:`RuntimeError`.
  :issue:`416`

- Fix a regression in 0.24.0 where iterators over an :class:`~bidict.OrderedBidict`
  raised :class:`RuntimeError`
  after a :meth:`~bidict.OrderedBidict.move_to_end` of an item already at that end,
  or a :meth:`~bidict.OrderedBidict.clear` when already empty,
  although neither changed the bidict.
  :issue:`416`

- Fix a bug where a custom ordered bidict class
  that lists a non-ordered bidict class ahead of its ordered base
  (e.g. ``class C(MyBidict, OrderedBidict)``)
  reversed the order of its backing mapping rather than its own,
  or was not reversible at all.
  Likewise, a bidict class now honors a ``__reversed__ = None`` opt-out
  declared by any of its bases,
  which was a regression in 0.22.0
  (or in 0.24.0, for one listed ahead of all its bidict bases).
  :issue:`420`

- Fix a bug where updating a mutable bidict from its own inverse,
  e.g. ``b |= b.inverse``,
  could raise :class:`RuntimeError`
  or silently give a different result than ``b | b.inverse``
  (e.g. skipping a :class:`~bidict.DuplicationError` it should have raised).
  It now gives the same result as ``b | b.inverse``.
  :issue:`413`

- Fix a bug where a write through an ordered bidict's inverse
  that collapsed two items into one,
  given an object equal to but distinct from a contained one,
  left the ordered bidict yielding the given object rather than the contained one,
  so that e.g. ``b.inverse[b[key]] is key`` no longer held.
  An update that failed after such a write did not fail clean either.
  :issue:`414`

- Fix a bug where replacing a contained key or value
  with one that has asymmetric equality with it
  (i.e. that compares equal to it, but not vice versa)
  could leave a bidict and its inverse out of sync,
  whether the write succeeded
  or was rolled back because the rest of an update failed.
  :issue:`414`

- Fix a bug where a write to or removal from an :class:`~bidict.OrderedBidict`
  that failed part-way through because one hash of a key or value raised
  (e.g. with a :class:`RecursionError` or :class:`MemoryError`)
  did not fail clean.
  The bidict could be left yielding an item it did not contain,
  omitting one it did,
  or raising :class:`KeyError` when iterated.
  :issue:`414`

- Fix a bug where a custom bidict whose backing mapping
  judges distinct keys or values equal
  (e.g. a case-insensitive mapping)
  skipped duplication checking when filled from another bidict,
  leaving its two backing mappings out of sync.
  :issue:`413`

- Fix a regression in 0.22.0 where a bidict compared unequal
  to any mapping whose ``items()`` is not set-like,
  such as a :class:`~weakref.WeakKeyDictionary`.
  A custom bidict backed by such mappings,
  as in the ``WeakrefBidict`` recipe in :doc:`extending`,
  compared unequal to every mapping, even itself.
  :issue:`430`

- Fix a bug where a value that equals anything, such as :data:`unittest.mock.ANY`,
  in a mapping compared with a bidict
  could fail to match a bidict value
  whose ``__eq__()`` returns ``False`` rather than ``NotImplemented`` for other types,
  depending on the mapping's type and the operand order
  (e.g. in an :class:`~collections.OrderedDict`, but not in a :class:`dict`).
  :issue:`430`

- Fix a bug where :meth:`~bidict.BidictBase.equals_order_sensitive`
  likewise failed to match such a value in the other mapping,
  whatever the mapping's type.
  :issue:`433`

- Fix a bug where a bidict was compared
  by the items its backing mapping stores,
  rather than by the items its ``items()`` yields,
  where the two differ:
  for a custom ordered bidict whose backing mapping normalizes keys
  (e.g. case-insensitively),
  or for a bidict whose class overrides ``items()``
  (or, for an ordered bidict, ``__iter__()``).
  :issue:`430`

- Fix a bug where ``==`` between a custom bidict
  whose backing mapping's ``items()`` is not a dict view
  (e.g. one backed by a :class:`~collections.UserDict` or a ``SortedDict``)
  and a mapping whose lookup rejects the bidict's keys
  (e.g. :data:`os.environ`, for keys that aren't :class:`str`\s)
  raised :class:`TypeError` rather than returning ``False``.
  :issue:`430`

- Fix a bug where a custom :class:`~bidict.OrderedBidict`
  whose forward backing mapping judges distinct keys equal
  (e.g. a case-insensitive mapping)
  raised :class:`KeyError`
  when filled with such keys,
  or when setting, popping, deleting, or moving an item
  by a key other than the contained one
  (e.g. ``'a'`` for a contained ``'A'``).
  A pop or deletion that raised this way also left the bidict corrupted.
  :issue:`414`

- Fix a bug where filling an empty custom bidict from another bidict
  did not fail clean
  if one of its backing mappings refused a write.
  :issue:`413`

- Fix a bug where a custom bidict whose backing mapping refused a removal
  requested by a key equal to but distinct from the contained one
  (e.g. ``del b[1.0]`` with ``1`` contained)
  put back the given key rather than the contained one,
  so that e.g. ``b.inverse[b[key]] is key`` no longer held.
  :issue:`414`

- Fix a regression in 0.24.0 where set operations on the views
  of a custom bidict backed by ``sortedcontainers.SortedDict``
  (as in the recipes in :doc:`extending`),
  or by another :class:`dict` subclass with views of its own,
  returned a ``SortedSet`` rather than a :class:`set`,
  and raised :class:`TypeError` for elements
  that could not be ordered against the contained ones.
  As in 0.23.1, such a bidict's views are no longer the backing mapping's own,
  so they no longer support e.g. indexing (``b.keys()[0]``),
  and ``x in b.items()`` now behaves as for a :class:`dict`
  when *x* is not a 2-tuple.
  :issue:`420`

- Fix a regression in 0.23.0 where an object
  that is iterable only via the legacy sequence protocol
  (i.e. that implements ``__getitem__`` but not ``__iter__``)
  was rejected with :class:`TypeError`.
  As with :class:`dict`, such objects are accepted again.
  :issue:`413`

- Fix a bug where ``x in b.items()``,
  for an ordered bidict *b* backed by :class:`dict`\s (the default),
  or for any bidict not backed by :class:`dict`\s,
  could raise :class:`TypeError` or :class:`ValueError`,
  or return ``True`` for e.g. a list ``[key, value]``,
  when *x* was not a 2-tuple,
  rather than return ``False``, as for a :class:`dict`.
  :issue:`416`
  :issue:`420`

- Fix a bug where ``repr(b.values())`` showed the inverse of *b*,
  which lists *b*'s values as its keys,
  and, for a non-ordered bidict, in a different order than the view yields them,
  rather than *b* itself, as ``collections.abc.ValuesView(b)`` does.
  For a non-ordered bidict backed by :class:`dict`\s,
  this was a regression in 0.24.0.
  :issue:`420`

- Fix a bug where :func:`repr` of a bidict raised :class:`RecursionError`
  when the repr of one of its keys or values included the bidict
  (or its inverse).
  As with :class:`~collections.OrderedDict`,
  such a nested reference now prints as ``...``.
  :issue:`420`

- Fix a bug where the ``keys()``, ``values()``, and ``items()`` views
  of a reversible custom bidict
  backed by mappings that are not :class:`dict`\s
  were not reversible,
  or, in the case of ``values()``,
  claimed to be but raised :class:`TypeError` from :func:`reversed`.
  :issue:`410`
  :issue:`420`

- Fix a bug where the ``keys()``, ``values()``, and ``items()`` views
  of a custom ordered bidict that opts out of :func:`reversed`
  (by setting ``__reversed__ = None``)
  claimed to be :class:`~collections.abc.Reversible`
  but raised :class:`TypeError` from :func:`reversed`.
  :issue:`420`

- Fix a regression in 0.21.1 where an :class:`~bidict.OnDup`
  whose actions are not :class:`~bidict.OnDupAction`\s
  (e.g. ``OnDup('RAISE', 'RAISE')``)
  raised :class:`AssertionError`
  when there was duplication for it to handle,
  or, under ``python -O``, silently acted as :attr:`~bidict.DROP_OLD`.
  It raises :class:`ValueError` again.
  :issue:`426`

- Fix a regression in 0.24.0 where bidict required ``typing_extensions``
  on Python 3.11.
  It again depends on nothing outside the standard library.
  :issue:`426`

- Fix a bug where type checkers inferred that
  :func:`reversed` of a :class:`~bidict.bidict`, :class:`~bidict.frozenbidict`,
  or :class:`~bidict.MutableBidict` (or of its inverse)
  yields its values rather than its keys,
  or rejected the call.
  As for a :class:`dict` subclass,
  opting out of :func:`reversed` with ``__reversed__ = None``
  now needs a suppression under mypy and pyright.
  :issue:`420`

- Fix a bug where type checkers rejected ``b |= other``
  for a mutable bidict *b*
  unless *other* was a :class:`~collections.abc.Mapping`,
  although, as for a :class:`dict`,
  it accepts anything :meth:`~bidict.MutableBidict.update` does.
  A subclass that overrides ``__ior__()``
  must now accept at least what :meth:`~bidict.MutableBidict.update` does.
  :issue:`426`

- Fix a regression in 0.21.4 where :func:`typing.get_type_hints`
  raised :class:`NameError` for :class:`~bidict.BidictBase` and its subclasses
  (e.g. :class:`~bidict.bidict`),
  including custom ones,
  which broke runtime tools that use it.
  :issue:`420`

- Fix a regression in 0.22.0 where a subclass of a bidict type
  could not pass class keyword arguments to a later base class,
  e.g. ``class B(bidict, Plugin, name='b')`` raised :class:`TypeError`.
  :issue:`420`

- Fix a regression in 0.22.0 where reading a bidict's
  :attr:`~bidict.BidictBase.inverse` from several threads at once,
  when it had not yet been accessed,
  could leave ``b.inverse.inverse`` permanently a different object than *b*
  (though one equal to it and sharing its contents).
  :issue:`426`

- Fix a performance regression in 0.24.0
  where removing an item from a :class:`~bidict.bidict` (or its inverse)
  was ~15% slower than in 0.23.1
  (~30% for :meth:`~bidict.MutableBidict.popitem`).
  Removal is as fast as in 0.23.1 again.
  :issue:`414`

- :meth:`~bidict.MutableBidict.update`,
  :meth:`~bidict.MutableBidict.putall`, and
  :meth:`~bidict.MutableBidict.forceupdate`
  are faster when they succeed with more items than the bidict contains:
  ~1.4-1.9x faster than in 0.24.1 for :class:`~bidict.bidict`,
  and ~3.1-4.8x for :class:`~bidict.OrderedBidict`.
  :issue:`413`

- ``==`` between two bidicts (without custom backing mappings)
  or between such a bidict and a :class:`dict`
  is ~1.9-6x faster than in 0.24.1.
  Other ``==`` comparisons which are not as common may be slower.
  :issue:`430`

- Accessing a bidict's :attr:`~bidict.BidictBase.inverse` once it exists
  is ~1.5x faster than in 0.24.1 on CPython 3.11,
  and ~1.7-2.2x on 3.12 and later,
  which also speeds up creating a :meth:`~bidict.BidictBase.values` view.
  On CPython, a bidict whose inverse has been accessed,
  together with that inverse,
  also takes up to ~1/3 less memory.
  :issue:`426`

- Changing the value of an existing key in an :class:`~bidict.OrderedBidict`
  is ~1.2x faster than in 0.24.1.
  :issue:`414`

- Iterating an ordered bidict's ``items()`` view
  is ~1.3x faster than in 0.24.1.
  :issue:`420`

- :func:`len` and :class:`bool` on a bidict's :meth:`~bidict.BidictBase.values` view
  and on an ordered bidict's views,
  and ``in`` on those views other than an ordered bidict's ``items()``,
  are ~1.7x faster than in 0.24.1.
  :issue:`420`

- Like a :class:`dict` subclass's views,
  the views that bidict provides itself
  (a bidict's :meth:`~bidict.BidictBase.values` view,
  and those of an ordered bidict
  or of a custom bidict not backed by :class:`dict`\s)
  no longer go through a subclass's
  ``__len__``, ``__contains__``, or ``__getitem__``,
  and so neither do e.g. :func:`repr` and
  :meth:`~bidict.BidictBase.equals_order_sensitive`, which use ``items()``.
  :issue:`420`

- The views that bidict provides itself,
  such as a non-ordered bidict's :meth:`~bidict.BidictBase.values` view
  and an ordered bidict's ``keys()`` and ``values()`` views,
  no longer have a per-instance ``__dict__``.
  Like :class:`dict` views, they are now smaller,
  and no longer accept arbitrary attributes or weak references.
  :issue:`420`

- Type checkers now accept :func:`reversed`
  of an ordered bidict's ``keys()``, ``values()``, and ``items()`` views.
  A subclass that overrides one of these methods
  must now declare a compatible return type
  (such as the private ``_KeysView``).
  :issue:`420`

- Type checkers now reject keyword arguments
  to :meth:`~bidict.MutableBidict.update` and
  :meth:`~bidict.MutableBidict.forceupdate`
  unless the bidict's keys may be :class:`str`,
  as they do for a :class:`dict`.
  Also as for a :class:`dict`,
  they now reject calling either method with no arguments
  on a bidict whose keys can't be :class:`str`.
  :issue:`426`

0.24.1 (2026-08-25)
-------------------

- Fix the ``RECORD`` file in the published 0.24.0 wheel
  by upgrading to a fixed version of ``uv_build``.
  :issue:`406`

- Fix a test failure on Python 3.15
  caused by changes to :class:`~collections.UserDict`.
  :issue:`407`


0.24.0 (2026-08-24)
-------------------

- Remove ``bidict.metadata`` and associated metadata from the
  :mod:`bidict` module (e.g. ``bidict.__version__``).
  Use e.g. :func:`importlib.metadata.metadata("bidict")["Version"]
  <importlib.metadata.metadata>` instead.

- Fix a bug where pickling or :func:`~copy.deepcopy`\ing an instance of a
  dynamically-generated inverse class
  (see :ref:`extending:Dynamic Inverse Class Generation`)
  could change the order of its items.
  :issue:`398`

  Pickles written by bidict 0.23.1 and earlier can no longer be read.
  They call the private ``BidictBase._from_other()``
  with an argument it no longer accepts,
  which was retained for no other purpose.
  Pickle compatibility across versions
  `has never been guaranteed
  <https://docs.python.org/3/library/pickle.html#comparison-with-json>`__,
  and dropping it here keeps
  :meth:`~bidict.BidictBase.__reduce__` free of special cases.

- Fix a bug where a non-ordered bidict's
  :meth:`~bidict.BidictBase.values` view
  could yield its values in a different order than
  :meth:`~bidict.BidictBase.keys` yields the corresponding keys,
  so that e.g. ``zip(b.keys(), b.values())``
  silently paired up the wrong keys and values.

- Fix a bug where :meth:`~bidict.MutableBidict.putall`
  and :meth:`~bidict.MutableBidict.update`
  could leave earlier items inserted when a later item in a bulk update
  raised a non-duplication exception,
  rather than failing clean.
  :issue:`389`

- Fix a bug where a bulk update did not fail clean at all
  when the :class:`~bidict.OnDup` in effect contained no
  :attr:`~bidict.RAISE` action –
  as with :meth:`~bidict.MutableBidict.forceupdate`,
  :meth:`~bidict.MutableBidict.putall` passed :attr:`~bidict.ON_DUP_DROP_OLD`,
  or :meth:`~bidict.MutableBidict.update` on a subclass
  that overrides :attr:`~bidict.BidictBase.on_dup`
  (e.g. the ``YoloBidict`` recipe in :doc:`extending`).
  Rollback was previously enabled only when a duplication error was possible,
  but a bulk update can also fail while unpacking an item,
  hashing a key or value, or writing to a backing mapping.
  Rollback is now always enabled for these methods.
  :issue:`392`

- Fix a bug where a write or removal that a custom backing mapping refused
  could leave a custom bidict's two backing mappings out of sync,
  breaking the bidirectional invariant,
  rather than failing clean.
  :issue:`401`
  :issue:`403`

- Fix a bug where mutating an :class:`~bidict.OrderedBidict`
  while iterating over it produced incorrect behavior
  rather than raising an error.
  :issue:`393`

- A bidict and its inverse now always refer to the same object
  for each contained key and value,
  rather than possibly to equivalent but distinct ones,
  so that e.g. ``b.inverse[b[key]] is key`` always holds.
  Writing an item whose key or value is equal to a contained one
  now keeps the object already contained,
  as :class:`dict` does when a key is overwritten,
  instead of keeping one object in each direction.
  *See also* :ref:`addendum:Equivalent but distinct \:class\:\`~collections.abc.Hashable\`\\s`
  :issue:`396`

- Fix a bug where setting an already-contained (key, value) pair
  spuriously raised :class:`~bidict.KeyAndValueDuplicationError`
  or ``AssertionError`` (rather than being a no-op, as documented)
  when the key or value has non-reflexive equality (e.g. *nan*)
  or asymmetric equality.
  :issue:`377`

- Fix a bug where set operations between an :class:`~bidict.OrderedBidict`'s
  keys view and its items view (or vice versa) raised :class:`TypeError`
  (or, for ``==``, returned the wrong result)
  rather than behaving like the equivalent plain :class:`dict` views.
  :issue:`376`

- Single-item writes such as
  :meth:`~bidict.MutableBidict.__setitem__`,
  :meth:`~bidict.MutableBidict.put`, and
  :meth:`~bidict.MutableBidict.forceput`
  are now ~6x faster:
  most of what they cost was never the write itself,
  but typing machinery being re-evaluated on every call.
  Iterating an :class:`~bidict.OrderedBidict` is also ~1.2x faster.
  Everything else is within a couple of percent of 0.23.1.

- A bidict backed by a :class:`dict` *subclass*
  now gets that mapping's own views from
  :meth:`~bidict.BidictBase.keys` and :meth:`~bidict.BidictBase.items`,
  as a bidict backed by an exact :class:`dict` already did.
  Previously only an exact :class:`dict` qualified,
  so such a bidict got generic views instead,
  which were not :class:`~collections.abc.Reversible`
  (even when the bidict itself was),
  had no ``.mapping`` attribute,
  and performed their set operations in Python rather than in C.
  This affects every backing mapping used in the recipes in :doc:`extending`,
  since :class:`collections.OrderedDict`,
  :class:`collections.defaultdict`,
  and ``sortedcontainers.SortedDict``
  are all :class:`dict` subclasses.

- Fix a bug where a subclass of a bidict class
  whose backing mappings are not :class:`~collections.abc.Reversible`
  could not itself be reversible,
  even when it specified backing mappings that are.

- Fix a bug where an :class:`~bidict.OrderedBidictBase` that is not an
  :class:`~bidict.OrderedBidict`
  could yield its items in the wrong order from
  :meth:`~bidict.OrderedBidictBase.keys`,
  :meth:`~bidict.OrderedBidictBase.items`,
  :meth:`~bidict.BidictBase.values`,
  :func:`repr`, and
  :meth:`~bidict.BidictBase.equals_order_sensitive`.


0.23.1 (2024-02-18)
-------------------

Fix a regression in 0.23.0 that could defeat type inference
of a bidict's key type and value type when running in Python 3.8 or 3.9.
:issue:`310`


0.23.0 (2024-02-14)
-------------------

Primarily, this release simplifies bidict by removing minor features
that are no longer necessary or that have little to no apparent usage,
and it also includes some performance optimizations.

Specifically, initializing or updating a bidict
is now up to 70% faster in microbenchmarks.

The changes in this release will also make it easier
to maintain and improve bidict in the future,
including further potential performance optimizations.

It also contains several other improvements.

- Drop support for Python 3.7,
  which reached end of life on 2023-06-27,
  and take advantage of features available in Python 3.8+.

- Remove ``FrozenOrderedBidict`` now that Python 3.7 is no longer supported.
  :class:`~bidict.frozenbidict` now provides everything
  that ``FrozenOrderedBidict`` provided
  (including :class:`reversibility <collections.abc.Reversible>`)
  on all supported Python versions,
  but with less space overhead.

- Remove ``namedbidict`` due to low usage.

- Remove the ``kv`` field of :class:`~bidict.OnDup`
  which specified the :class:`~bidict.OnDupAction` to take
  in the case of :ref:`basic-usage:key and value duplication`.
  The :attr:`~bidict.OnDup.val` field now specifies the action to take
  in the case of
  :ref:`basic-usage:key and value duplication`
  as well as
  :ref:`just value duplication <basic-usage:values must be unique>`.

- Improve type hints for the
  :attr:`~bidict.BidictBase.inv` shortcut alias
  for :attr:`~bidict.BidictBase.inverse`.

- Fix a bug where calls like
  ``bidict(None)``, ``bi.update(False)``, etc.
  would fail to raise a :class:`TypeError`.

- All :meth:`~bidict.BidictBase.__init__`,
  :meth:`~bidict.MutableBidict.update`,
  and related methods
  now handle `SupportsKeysAndGetItem
  <https://github.com/python/typeshed/blob/3eb9ff/stdlib/_typeshed/__init__.pyi#L128-L131>`__
  objects that are not :class:`~collections.abc.Mapping`\s
  the same way that `MutableMapping.update()
  <https://github.com/python/cpython/blob/v3.11.5/Lib/_collections_abc.py#L943>`__ does,
  before falling back to handling the provided object as an iterable of pairs.

- The :func:`repr` of ordered bidicts now matches that of regular bidicts,
  e.g. ``OrderedBidict({1: 1})`` rather than ``OrderedBidict([(1, 1)])``.

  (Accordingly, the ``bidict.__repr_delegate__`` field has been removed
  now that it's no longer needed.)

  This tracks with the change to :class:`collections.OrderedDict`\'s :func:`repr`
  `in Python 3.12 <https://github.com/python/cpython/pull/101661>`__.

- Test with Python 3.12 in CI.

  Note: Older versions of bidict also support Python 3.12,
  even though they don't explicitly declare support for it.

- Drop use of `Trove classifiers <https://github.com/pypa/trove-classifiers>`__
  that declare support for specific Python versions in package metadata.


0.22.1 (2022-12-31)
-------------------

- Only include the source code in the source distribution.
  This reduces the size of the source distribution
  from ~200kB to ~30kB.

- Fix the return type hint of :func:`bidict.inverted`
  to return an :class:`~collections.abc.Iterator`,
  rather than an :class:`~collections.abc.Iterable`.


0.22.0 (2022-03-23)
-------------------

- Drop support for Python 3.6, which reached end of life on 2021-12-23
  and is no longer supported by pip as of pip version 22.
  Take advantage of this to reduce bidict's maintenance costs.

- Use mypy-appeasing explicit re-exports in ``__init__.py``
  (e.g. ``import x as x``)
  so that mypy no longer gives you an implicit re-export error
  if you run it with ``--no-implicit-reexport`` (or ``--strict``)
  against code that imports from :mod:`bidict`.

- Update the implementations and type annotations of
  :meth:`bidict.BidictBase.keys` and
  :meth:`bidict.BidictBase.values` to make use of the new
  :class:`~bidict.BidictKeysView` type,
  which works a bit better with type checkers.

- Inverse bidict instances are now computed lazily the first time
  the :attr:`~bidict.BidictBase.inverse` attribute is accessed
  rather than being computed eagerly during initialization.
  (A bidict's backing, inverse, one-way mapping
  is still kept in sync eagerly as any mutations are made,
  to preserve key- and value-uniqueness.)

- Optimize initializing a bidict with another bidict.
  In a microbenchmark on Python 3.10,
  this now performs over **2x faster**.

- Optimize updating an empty bidict with another bidict.
  In a microbenchmark on Python 3.10,
  this now performs **60-75% faster**.

- Optimize :meth:`~bidict.BidictBase.copy`.
  In a microbenchmark on Python 3.10,
  this now performs **10-20x faster**.

- Optimize rolling back
  :ref:`failed updates to a bidict <basic-usage:Updates Fail Clean>`
  in the case that the number of items passed to the update call
  can be determined to be larger than the bidict being updated.
  Previously this rollback was O(n) in the number of items passed.
  Now it is O(1), i.e. **unboundedly faster**.

- Optimize :meth:`bidict.BidictBase.__contains__`
  (the method called when you run ``key in mybidict``).
  In a microbenchmark on Python 3.10,
  this now performs over **3-10x faster** in the False case,
  and at least **50% faster** in the True case.

- Optimize :meth:`bidict.BidictBase.__eq__`
  (the method called when you run ``mybidict == other``).
  In a microbenchmark on Python 3.10,
  this now performs **15-25x faster** for ordered bidicts,
  and **7-12x faster** for unordered bidicts.

- Optimize :meth:`~bidict.BidictBase.equals_order_sensitive`.
  In a microbenchmark on Python 3.10,
  this now performs **2x faster** for ordered bidicts
  and **60-90% faster** for unordered bidicts.

- Optimize the
  :class:`~collections.abc.MappingView` objects returned by
  :meth:`bidict.OrderedBidict.keys <bidict.OrderedBidictBase.keys>`,
  :meth:`bidict.OrderedBidict.values <bidict.BidictBase.values>`, and
  :meth:`bidict.OrderedBidict.items <bidict.OrderedBidictBase.items>`
  to delegate to backing ``dict_keys`` and ``dict_items``
  objects if available, which are much faster in CPython.
  For example, in a microbenchmark on Python 3.10,
  ``orderedbi.items() == d.items()``
  now performs **30-50x faster**.

- Fix a bug where
  :meth:`bidict.BidictBase.__eq__` was always returning False
  rather than :obj:`NotImplemented`
  in the case that the argument was not a
  :class:`~collections.abc.Mapping`,
  defeating the argument's own ``__eq__()`` if implemented.
  As a notable example, bidicts now correctly compare equal to
  :obj:`unittest.mock.ANY`.

- :class:`bidict.BidictBase` now adds a ``__reversed__`` implementation
  to subclasses that don't have an overridden implementation
  depending on whether both their backing mappings are
  :class:`~collections.abc.Reversible`.
  Previously, a ``__reversed__`` implementation was only added to
  :class:`~bidict.BidictBase` when ``BidictBase._fwdm_cls`` was
  :class:`~collections.abc.Reversible`.
  So if a :class:`~bidict.BidictBase` subclass set its ``_fwdm_cls``
  to a non-reversible mutable mapping,
  it would also have to manually set its ``__reversed__`` attribute to None
  to override the implementation inherited from :class:`~bidict.BidictBase`.
  This is no longer necessary thanks to bidict's new
  :meth:`object.__init_subclass__` logic.

- The
  :class:`~collections.abc.MappingView` objects
  returned by
  :meth:`bidict.OrderedBidict.keys <bidict.OrderedBidictBase.keys>`,
  :meth:`bidict.OrderedBidict.values <bidict.BidictBase.values>`, and
  :meth:`bidict.OrderedBidict.items <bidict.OrderedBidictBase.items>`
  are now
  :class:`~collections.abc.Reversible`.
  (This was already the case for unordered bidicts
  when running on Python 3.8+.)

- Add support for Python 3.9-style dict merge operators
  (`PEP 584 <https://www.python.org/dev/peps/pep-0584/>`__).

  See `the tests <https://github.com/jab/bidict/blob/main/tests/>`__
  for examples.

- Update docstrings for
  :meth:`bidict.BidictBase.keys`,
  :meth:`bidict.BidictBase.values`, and
  :meth:`bidict.BidictBase.items`
  to include more details.

- ``namedbidict`` now
  exposes the passed-in *keyname* and *valname*
  in the corresponding properties on the generated class.

- ``namedbidict`` now requires *base_type*
  to be a subclass of :class:`~bidict.BidictBase`,
  but no longer requires *base_type* to provide
  an ``_isinv`` attribute,
  which :class:`~bidict.BidictBase` subclasses no longer provide.

- When attempting to pickle a bidict's inverse whose class was
  :ref:`dynamically generated
  <extending:Dynamic Inverse Class Generation>`,
  and no reference to the dynamically-generated class has been stored
  anywhere in :data:`sys.modules` where :mod:`pickle` can find it,
  the pickle call is now more likely to succeed
  rather than failing with a :class:`~pickle.PicklingError`.

- Remove the use of slots from (non-ABC) bidict types.

  This better matches the mapping implementations in Python's standard library,
  and significantly reduces code complexity and maintenance burden.
  The memory savings conferred by using slots are not noticeable
  unless you're creating millions of bidict instances anyway,
  which is an extremely unusual usage pattern.

  Of course, bidicts can still contain millions (or more) items
  (which is not an unusual usage pattern)
  without using any more memory than before these changes.
  Notably, slots are still used in the internal linked list nodes of ordered bidicts
  to save memory, since as many node instances are created as there are items inserted.


0.21.4 (2021-10-23)
-------------------

Explicitly declare support for Python 3.10
as well as some minor internal improvements.


0.21.3 (2021-09-05)
-------------------

- All bidicts now provide the :meth:`~bidict.BidictBase.equals_order_sensitive` method,
  not just :class:`~bidict.OrderedBidict`\s.

  Since support for Python < 3.6 was dropped in v0.21.0,
  :class:`dict`\s provide a deterministic ordering
  on all supported Python versions,
  and as a result, all bidicts do too.
  So now even non-:class:`Ordered <bidict.OrderedBidict>` bidicts
  might as well provide :meth:`~bidict.BidictBase.equals_order_sensitive`.

  See the updated
  :ref:`other-bidict-types:What about order-preserving dicts?` docs for more info.

- Take better advantage of the fact that dicts became
  :class:`reversible <collections.abc.Reversible>` in Python 3.8.

  Specifically, now even non-:class:`Ordered <bidict.OrderedBidict>` bidicts
  provide a :meth:`~bidict.BidictBase.__reversed__` implementation on Python 3.8+
  that calls :func:`reversed` on the backing ``_fwdm`` mapping.

  As a result, if you are using Python 3.8+,
  :class:`~bidict.frozenbidict` now gives you everything that
  ``FrozenOrderedBidict`` gives you,
  but with less space overhead.

- Drop `setuptools_scm <https://github.com/pypa/setuptools_scm>`__
  as a ``setup_requires`` dependency.

- Remove the ``bidict.__version_info__`` attribute.


0.21.2 (2020-09-07)
-------------------

- Include `py.typed <https://www.python.org/dev/peps/pep-0561/#packaging-type-information>`__
  file to mark :mod:`bidict` as type hinted.


0.21.1 (2020-09-07)
-------------------

This release was yanked and replaced with the 0.21.2 release,
which actually provides the intended changes.


0.21.0 (2020-08-22)
-------------------

- :mod:`bidict` now provides
  `type hints <https://www.python.org/dev/peps/pep-0484/>`__! ⌨️ ✅

  Adding type hints to :mod:`bidict` poses particularly interesting challenges
  due to the combination of generic types,
  dynamically-generated types
  (such as :ref:`inverse bidict classes <extending:Dynamic Inverse Class Generation>`
  and ``namedbidict``\s),
  and complicating optimizations
  such as the use of slots and weakrefs.

  It didn't take long to hit bugs and missing features
  in the state of the art for type hinting in Python today,
  e.g. missing higher-kinded types support
  (`python/typing#548 <https://github.com/python/typing/issues/548#issuecomment-621195693>`__),
  too-narrow type hints for :class:`collections.abc.Mapping`
  (`python/typeshed#4435 <https://github.com/python/typeshed/issues/4435>`__),
  a :class:`typing.Generic` bug in Python 3.6
  (`BPO-41451 <https://bugs.python.org/issue41451>`__), etc.

  That said, this release should provide a solid foundation
  for code using :mod:`bidict` that enables static type checking.

  As always, if you spot any opportunities to improve :mod:`bidict`
  (including its new type hints),
  please don't hesitate to submit a PR!

- Add :class:`bidict.MutableBidirectionalMapping` ABC.

  The :ref:`other-bidict-types:Bidict Types Diagram` has been updated accordingly.

- Drop support for Python 3.5,
  which reaches end of life on 2020-09-13,
  represents a tiny percentage of bidict downloads on
  `PyPI Stats <https://pypistats.org/packages/bidict>`__,
  and lacks support for
  `variable type hint syntax <https://www.python.org/dev/peps/pep-0526/>`__,
  `ordered dicts <https://stackoverflow.com/a/39980744>`__,
  and :attr:`object.__init_subclass__`.

- Remove the no-longer-needed ``bidict.compat`` module.

- Move :ref:`inverse bidict class access <extending:Dynamic Inverse Class Generation>`
  from a property to an attribute set in
  :attr:`~bidict.BidictBase.__init_subclass__`,
  to save function call overhead on repeated access.

- :meth:`bidict.OrderedBidictBase.__iter__` no longer accepts
  a ``reverse`` keyword argument so that it matches the signature of
  :meth:`container.__iter__`.

- Set the ``__module__`` attribute of various :mod:`bidict` types
  (using :func:`sys._getframe` when necessary)
  so that private, internal modules are not exposed
  e.g. in classes' repr strings.

- ``namedbidict`` now immediately raises :class:`TypeError`
  if the provided ``base_type`` does not provide
  ``_isinv`` or :meth:`~object.__getstate__`,
  rather than succeeding with a class whose instances may raise
  :class:`AttributeError` when these attributes are accessed.


0.20.0 (2020-07-23)
-------------------

The following breaking changes are expected to affect few if any users.

Remove APIs deprecated in the previous release:

- ``bidict.OVERWRITE`` and ``bidict.IGNORE``.

- The ``on_dup_key``, ``on_dup_val``, and ``on_dup_kv`` arguments of
  :meth:`~bidict.MutableBidict.put` and :meth:`~bidict.MutableBidict.putall`.

- The ``on_dup_key``, ``on_dup_val``, and ``on_dup_kv``
  :class:`~bidict.bidict` class attributes.

- Remove ``bidict.BidirectionalMapping.__subclasshook__``
  due to lack of use and maintenance cost.

  Fixes a bug introduced in 0.15.0
  that caused any class with an ``inverse`` attribute
  to be incorrectly considered a subclass of :class:`collections.abc.Mapping`.
  :issue:`111`


0.19.0 (2020-01-09)
-------------------

- Drop support for Python 2
  :ref:`as promised in v0.18.2 <changelog:0.18.2 (2019-09-08)>`.

  The ``bidict.compat`` module has been pruned accordingly.

  This makes bidict more efficient on Python 3
  and enables further improvement to bidict in the future.

- Deprecate ``bidict.OVERWRITE`` and ``bidict.IGNORE``.
  A :class:`UserWarning` will now be emitted if these are used.

  :attr:`bidict.DROP_OLD` and :attr:`bidict.DROP_NEW` should be used instead.

- Rename ``DuplicationPolicy`` to :class:`~bidict.OnDupAction`
  (and implement it via an :class:`~enum.Enum`).

  An :class:`~bidict.OnDupAction` may be one of
  :attr:`~bidict.RAISE`,
  :attr:`~bidict.DROP_OLD`, or
  :attr:`~bidict.DROP_NEW`.

- Expose the new :class:`~bidict.OnDup` class
  to contain the three :class:`~bidict.OnDupAction`\s
  that should be taken upon encountering
  the three kinds of duplication that can occur
  (*key*, *val*, *kv*).

- Provide the
  :attr:`~bidict.ON_DUP_DEFAULT`,
  :attr:`~bidict.ON_DUP_RAISE`, and
  :attr:`~bidict.ON_DUP_DROP_OLD`
  :class:`~bidict.OnDup` convenience instances.

- Deprecate the
  ``on_dup_key``, ``on_dup_val``, and ``on_dup_kv`` arguments
  of :meth:`~bidict.MutableBidict.put` and :meth:`~bidict.MutableBidict.putall`.
  A :class:`UserWarning` will now be emitted if these are used.

  These have been subsumed by the new *on_dup* argument,
  which takes an :class:`~bidict.OnDup` instance.

  Use it like this: ``bi.put(1, 2, OnDup(key=RAISE, val=...))``.
  Or pass one of the instances already provided,
  such as :attr:`~bidict.ON_DUP_DROP_OLD`.
  Or just don't pass an *on_dup* argument
  to use the default value of :attr:`~bidict.ON_DUP_RAISE`.

  The :ref:`basic-usage:Values Must Be Unique` docs
  have been updated accordingly.

- Deprecate the
  ``on_dup_key``, ``on_dup_val``, and ``on_dup_kv``
  :class:`~bidict.bidict` class attributes.
  A :class:`UserWarning` will now be emitted if these are used.

  These have been subsumed by the new
  :attr:`~bidict.BidictBase.on_dup` class attribute,
  which takes an :class:`~bidict.OnDup` instance.

  See the updated :doc:`extending` docs for example usage.

- Improve the more efficient implementations of
  ``bidict.BidirectionalMapping.keys``,
  ``bidict.BidirectionalMapping.values``, and
  ``bidict.BidirectionalMapping.items``,
  and now also provide a more efficient implementation of
  ``bidict.BidirectionalMapping.__iter__``
  by delegating to backing :class:`dict`\s
  in the bidict types for which this is possible.

- Move
  :meth:`bidict.BidictBase.values` to
  ``bidict.BidirectionalMapping.values``,
  since the implementation is generic.

- No longer use ``__all__`` in :mod:`bidict`'s ``__init__.py``.


0.18.4 (2020-11-02)
-------------------

- Backport fix from v0.20.0
  that removes ``bidict.BidirectionalMapping.__subclasshook__``
  due to lack of use and maintenance cost.


0.18.3 (2019-09-22)
-------------------

- Improve validation of names passed to ``namedbidict``:
  Use :meth:`str.isidentifier` on Python 3,
  and a better regex on Python 2.

- On Python 3,
  set :attr:`~definition.__qualname__` on ``namedbidict`` classes
  based on the provided ``typename`` argument.


0.18.2 (2019-09-08)
-------------------

- Warn that Python 2 support will be dropped in a future release
  when Python 2 is detected.


0.18.1 (2019-09-03)
-------------------

- Fix a regression introduced by the memory optimizations added in 0.15.0
  which caused
  :func:`deepcopied <copy.deepcopy>` and
  :func:`unpickled <pickle.loads>`
  bidicts to have their inverses set incorrectly.
  :issue:`94`


0.18.0 (2019-02-14)
-------------------

- Rename ``bidict.BidirectionalMapping.inv`` to :attr:`~bidict.BidirectionalMapping.inverse`
  and make :attr:`bidict.BidictBase.inv` an alias for :attr:`~bidict.BidictBase.inverse`.
  :issue:`86`

- ``bidict.BidirectionalMapping.__subclasshook__`` now requires an ``inverse`` attribute
  rather than an ``inv`` attribute for a class to qualify as a virtual subclass.
  This breaking change is expected to affect few if any users.

- Add Python 2/3-compatible ``bidict.compat.collections_abc`` alias.

- Stop testing Python 3.4 on CI,
  and warn when Python 3 < 3.5 is detected
  rather than Python 3 < 3.3.

  Python 3.4 reaches `end of life <https://www.python.org/dev/peps/pep-0429/>`__ on 2019-03-18.
  As of January 2019, 3.4 represents only about 3% of bidict downloads on
  `PyPI Stats <https://pypistats.org/packages/bidict>`__.


0.17.5 (2018-11-19)
-------------------

Improvements to performance and delegation logic,
with minor breaking changes to semi-private APIs.

- Remove the ``__delegate__`` instance attribute added in the previous release.
  It was overly general and not worth the cost.

  Instead of checking ``self.__delegate__`` and delegating accordingly
  each time a possibly-delegating method is called,
  revert back to using "delegated-to-fwdm" mixin classes
  (now found in ``bidict._delegating_mixins``),
  and resurrect a mutable bidict parent class that omits the mixins
  as :class:`bidict.MutableBidict`.

- Rename ``__repr_delegate__`` to ``_repr_delegate``.


0.17.4 (2018-11-14)
-------------------

Minor code, interop, and (semi-)private API improvements.

- :class:`~bidict.OrderedBidict` optimizations and code improvements.

  Use ``bidict``\s for the backing ``_fwdm`` and ``_invm`` mappings,
  obviating the need to store key and value data in linked list nodes.

- Refactor proxied- (i.e. delegated-) to-``_fwdm`` logic
  for better composability and interoperability.

  Drop the ``_Proxied*`` mixin classes
  and instead move their methods
  into :class:`~bidict.BidictBase`,
  which now checks for an object defined by the
  ``BidictBase.__delegate__`` attribute.
  The ``BidictBase.__delegate__`` object
  will be delegated to if the method is available on it,
  otherwise a default implementation
  (e.g. inherited from :class:`~collections.abc.Mapping`)
  will be used otherwise.
  Subclasses may set ``__delegate__ = None`` to opt out.

  Consolidate ``_MutableBidict`` into :class:`bidict.bidict`
  now that the dropped mixin classes make it unnecessary.

- Change ``__repr_delegate__``
  to simply take a type like :class:`dict` or :class:`list`.

- Upgrade to latest major
  `sortedcontainers <https://github.com/grantjenks/python-sortedcontainers>`__
  version (from v1 to v2)
  for the :ref:`extending:\`\`SortedBidict\`\` Recipes`.

- ``bidict.compat.{view,iter}{keys,values,items}`` on Python 2
  no longer assumes the target object implements these methods,
  as they're not actually part of the
  :class:`~collections.abc.Mapping` interface,
  and provides fallback implementations when the methods are unavailable.
  This allows the :ref:`extending:\`\`SortedBidict\`\` Recipes`
  to continue to work with sortedcontainers v2 on Python 2.


0.17.3 (2018-09-18)
-------------------

- Improve packaging by adding a pyproject.toml
  and by including more supporting files in the distribution.
  `#81 <https://github.com/jab/bidict/pull/81>`__

- Drop pytest-runner and support for running tests via ``python setup.py test``
  in preference to ``pytest`` or ``python -m pytest``.


0.17.2 (2018-04-30)
-------------------

**Memory usage improvements**

- Use less memory in the linked lists that back
  :class:`~bidict.OrderedBidict`\s
  by storing node data unpacked
  rather than in (key, value) tuple objects.


0.17.1 (2018-04-28)
-------------------

**Bugfix Release**

Fix a regression in 0.17.0 that could cause erroneous behavior
when updating items of an :class:`~bidict.OrderedBidict`'s inverse,
e.g. ``some_ordered_bidict.inv[foo] = bar``.


0.17.0 (2018-04-25)
-------------------

**Speedups and memory usage improvements**

- Pass
  :meth:`~bidict.BidictBase.keys`,
  :meth:`~bidict.BidictBase.values`, and
  :meth:`~bidict.BidictBase.items` calls
  (as well as their ``iter*`` and ``view*`` counterparts on Python 2)
  through to the backing ``_fwdm`` and ``_invm`` dicts
  so that they run as fast as possible
  (i.e. at C speed on CPython),
  rather than using the slower implementations
  inherited from :class:`collections.abc.Mapping`.

- Use weakrefs in the linked lists that back
  :class:`~bidict.OrderedBidict`\s
  to avoid creating strong reference cycles.

  Memory for an ordered bidict that you create
  can now be reclaimed in CPython
  as soon as you no longer hold any references to it,
  rather than having to wait until the next garbage collection.
  `#71 <https://github.com/jab/bidict/pull/71>`__


**Misc**

- Add ``bidict.__version_info__`` attribute
  to complement ``bidict.__version__``.


0.16.0 (2018-04-06)
-------------------

Minor code and efficiency improvements to
:func:`~bidict.inverted` and
``bidict._iter._iteritems_args_kw``
(formerly ``bidict.pairs()``).


**Minor Breaking API Changes**

The following breaking changes are expected to affect few if any users.

- Rename ``bidict.pairs()`` → ``bidict._iter._iteritems_args_kw``.


0.15.0 (2018-03-29)
-------------------

**Speedups and memory usage improvements**

- Use :ref:`slots` to speed up bidict attribute access and reduce memory usage.
  On Python 3,
  instantiating a large number of bidicts now uses ~57% the amount of memory
  that it used before,
  and on Python 2 only ~33% the amount of memory that it used before,
  in a simple but representative
  `benchmark <https://github.com/jab/bidict/pull/56#issuecomment-368203591>`__.

- Use weakrefs to refer to a bidict's inverse internally,
  no longer creating a strong reference cycle.
  Memory for a bidict that you create can now be reclaimed
  in CPython as soon as you no longer hold any references to it,
  rather than having to wait for the next garbage collection.
  See the new
  :ref:`addendum:\`\`bidict\`\` Avoids Reference Cycles`
  documentation.
  :issue:`24`

- Make :func:`bidict.BidictBase.__eq__` significantly
  more speed- and memory-efficient when comparing to
  a non-:class:`dict` :class:`~collections.abc.Mapping`.
  (``Mapping.__eq__()``\'s inefficient implementation will now never be used.)
  The implementation is now more reusable as well.

- Make :func:`bidict.OrderedBidictBase.__iter__` as well as
  equality comparison slightly faster for ordered bidicts.

**Minor Bugfixes**

- ``namedbidict`` now verifies that the provided
  ``keyname`` and ``valname`` are distinct,
  raising :class:`ValueError` if they are equal.

- ``namedbidict`` now raises :class:`TypeError`
  if the provided ``base_type``
  is not a :class:`~bidict.BidirectionalMapping`.

- If you create a custom bidict subclass whose ``_fwdm_cls``
  differs from its ``_invm_cls``
  (as in the ``FwdKeySortedBidict`` example
  from the :ref:`extending:\`\`SortedBidict\`\` Recipes`),
  the inverse bidirectional mapping type
  (with ``_fwdm_cls`` and ``_invm_cls`` swapped)
  is now correctly computed and used automatically
  for your custom bidict's
  :attr:`~bidict.BidictBase.inverse` bidict.

**Misc**

- Classes no longer have to provide an ``__inverted__``
  attribute to be considered virtual subclasses of
  :class:`~bidict.BidirectionalMapping`.

- If :func:`bidict.inverted` is passed
  an object with an ``__inverted__`` attribute,
  it now ensures it is :func:`callable`
  before returning the result of calling it.

- :func:`~bidict.BidictBase.__repr__` no longer checks for a ``__reversed__``
  method to determine whether to use an ordered or unordered-style repr.
  It now calls the new ``__repr_delegate__`` instead
  (which may be overridden if needed), for better composability.

**Minor Breaking API Changes**

The following breaking changes are expected to affect few if any users.

- Split back out the :class:`~bidict.BidictBase` class
  from :class:`~bidict.frozenbidict`
  and :class:`~bidict.OrderedBidictBase`
  from ``FrozenOrderedBidict``,
  reverting the merging of these in 0.14.0.
  Having e.g. ``issubclass(bidict, frozenbidict) == True`` was confusing,
  so this change restores ``issubclass(bidict, frozenbidict) == False``.

  See the updated :ref:`other-bidict-types:Bidict Types Diagram`
  and :ref:`other-bidict-types:Polymorphism` documentation.

- Rename:

  - ``bidict.BidictBase.fwdm`` → ``._fwdm``
  - ``bidict.BidictBase.invm`` → ``._invm``
  - ``bidict.BidictBase.fwd_cls`` → ``._fwdm_cls``
  - ``bidict.BidictBase.inv_cls`` → ``._invm_cls``
  - ``bidict.BidictBase.isinv`` → ``._isinv``

  Though overriding ``_fwdm_cls`` and ``_invm_cls`` remains supported
  (see :doc:`extending`),
  this is not a common enough use case to warrant public names.
  Most users do not need to know or care about any of these.

- The :attr:`~bidict.RAISE`,
  ``OVERWRITE``, and ``IGNORE``
  duplication policies are no longer available as attributes of
  ``DuplicationPolicy``,
  and can now only be accessed as attributes of
  the :mod:`bidict` module namespace,
  which was the canonical way to refer to them anyway.
  It is now no longer possible to create an infinite chain like
  ``DuplicationPolicy.RAISE.RAISE.RAISE...``

- Make ``bidict.pairs()`` and :func:`bidict.inverted`
  no longer importable from ``bidict.util``,
  and now only importable from the top-level :mod:`bidict` module.
  (``bidict.util`` was renamed ``bidict._util``.)

- Pickling ordered bidicts now requires
  at least version 2 of the pickle protocol.
  If you are using Python 3,
  :obj:`pickle.DEFAULT_PROTOCOL` is 3 anyway,
  so this will not affect you.
  However if you are using in Python 2,
  :obj:`~pickle.DEFAULT_PROTOCOL` is 0,
  so you must now explicitly specify the version
  in your :func:`pickle.dumps` calls,
  e.g. ``pickle.dumps(ob, 2)``.

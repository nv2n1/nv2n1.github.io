---
title: "__gnu_parallel(3)"
name: "__gnu_parallel"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel/"
description: "__gnu_parallel – GNU parallel code for public use."
---

<p>__gnu_parallel – GNU parallel code for public use.</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>struct __accumulate_binop_reduct General reduction, using a binary operator. struct __accumulate_selector std::accumulate() selector. struct __adjacent_difference_selector Selector that returns the difference between two adjacent __elements. struct __adjacent_find_selector Test predicate on two adjacent elements. class __binder1st Similar to std::binder1st, but giving the argument types explicitly. class __binder2nd Similar to std::binder2nd, but giving the argument types explicitly. struct __count_if_selector std::count_if () selector. struct __count_selector std::count() selector. struct __fill_selector std::fill() selector. struct __find_first_of_selector Test predicate on several elements. struct __find_if_selector Test predicate on a single element, used for std::find() and std::find_if (). struct __for_each_selector std::for_each() selector. struct __generate_selector std::generate() selector. struct __generic_find_selector Base class of all __gnu_parallel::__find_template selectors. struct __generic_for_each_selector Generic __selector for embarrassingly parallel functions. struct __identity_selector Selector that just returns the passed iterator. struct __inner_product_selector std::inner_product() selector. struct __max_element_reduct Reduction for finding the maximum element, using a comparator. struct __min_element_reduct Reduction for finding the maximum element, using a comparator. struct __mismatch_selector Test inverted predicate on a single element. struct __multiway_merge_3_variant_sentinel_switch Switch for 3-way merging with __sentinels turned off. struct __multiway_merge_3_variant_sentinel_switch&lt; true, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt; Switch for 3-way merging with __sentinels turned on. struct __multiway_merge_4_variant_sentinel_switch Switch for 4-way merging with __sentinels turned off. struct __multiway_merge_4_variant_sentinel_switch&lt; true, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt; Switch for 4-way merging with __sentinels turned on. struct __multiway_merge_k_variant_sentinel_switch Switch for k-way merging with __sentinels turned on. struct __multiway_merge_k_variant_sentinel_switch&lt; false, __stable, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt; Switch for k-way merging with __sentinels turned off. struct __replace_if_selector std::replace() selector. struct __replace_selector std::replace() selector. struct __transform1_selector std::transform() __selector, one input sequence variant. struct __transform2_selector std::transform() __selector, two input sequences variant. class __unary_negate Similar to std::unary_negate, but giving the argument types explicitly. struct _DRandomShufflingGlobalData Data known to every thread participating in __gnu_parallel::__parallel_random_shuffle(). struct _DRSSorterPU Local data for a thread participating in __gnu_parallel::__parallel_random_shuffle(). struct _DummyReduct Reduction function doing nothing. class _EqualFromLess Constructs predicate for equality from strict weak ordering predicate. struct _EqualTo Similar to std::equal_to, but allows two different types. class _GuardedIterator _Iterator wrapper supporting an implicit supremum at the end of the sequence, dominating all comparisons. class _IteratorPair A pair of iterators. The usual iterator operations are applied to both child iterators. class _IteratorTriple A triple of iterators. The usual iterator operations are applied to all three child iterators. struct _Job One __job for a certain thread. struct _Less Similar to std::less, but allows two different types. class _Lexicographic Compare __a pair of types lexicographically, ascending. class _LexicographicReverse Compare __a pair of types lexicographically, descending. class _LoserTree Stable _LoserTree variant. class _LoserTree&lt; false, _Tp, _Compare &gt; Unstable _LoserTree variant. class _LoserTreeBase Guarded loser/tournament tree. class _LoserTreePointer Stable _LoserTree implementation. class _LoserTreePointer&lt; false, _Tp, _Compare &gt; Unstable _LoserTree implementation. class _LoserTreePointerBase Base class of _Loser Tree implementation using pointers. class _LoserTreePointerUnguarded Stable unguarded _LoserTree variant storing pointers. class _LoserTreePointerUnguarded&lt; false, _Tp, _Compare &gt; Unstable unguarded _LoserTree variant storing pointers. class _LoserTreePointerUnguardedBase Unguarded loser tree, keeping only pointers to the elements in the tree structure. struct _LoserTreeTraits Traits for determining whether the loser tree should use pointers or copies. class _LoserTreeUnguarded Stable implementation of unguarded _LoserTree. class _LoserTreeUnguarded&lt; false, _Tp, _Compare &gt; Non-Stable implementation of unguarded _LoserTree. class _LoserTreeUnguardedBase Base class for unguarded _LoserTree implementation. struct _Multiplies Similar to std::multiplies, but allows two different types. struct _Nothing Functor doing nothing. struct _Piece Subsequence description. struct _Plus Similar to std::plus, but allows two different types. struct _PMWMSSortingData Data accessed by all threads. class _PseudoSequence Sequence that conceptually consists of multiple copies of the same element. The copies are not stored explicitly, of course. class _PseudoSequenceIterator _Iterator associated with __gnu_parallel::_PseudoSequence. If features the usual random-access iterator functionality. struct _QSBThreadLocal Information local to one thread in the parallel quicksort run. class _RandomNumber Random number generator, based on the Mersenne twister. class _RestrictedBoundedConcurrentQueue Double-ended queue of bounded size, allowing lock-free atomic access. push_front() and pop_front() must not be called concurrently to each other, while pop_back() can be called concurrently at all times. empty(), size(), and top() are intentionally not provided. Calling them would not make sense in a concurrent setting. struct _SamplingSorter Stable sorting functor. struct _SamplingSorter&lt; false, _RAIter, _StrictWeakOrdering &gt; Non-__stable sorting functor. struct _Settings class _Settings Run-time settings for the parallel mode including all tunable parameters. struct _SplitConsistently Split consistently. struct _SplitConsistently&lt; false, _RAIter, _Compare, _SortingPlacesIterator &gt; Split by sampling. struct _SplitConsistently&lt; true, _RAIter, _Compare, _SortingPlacesIterator &gt; Split by exact splitting. struct balanced_quicksort_tag Forces parallel sorting using balanced quicksort at compile time. struct balanced_tag Recommends parallel execution using dynamic load-balancing at compile time. struct constant_size_blocks_tag Selects the constant block size variant for std::find(). struct default_parallel_tag Recommends parallel execution using the default parallel algorithm. struct equal_split_tag Selects the equal splitting variant for std::find(). struct exact_tag Forces parallel merging with exact splitting, at compile time. struct find_tag Base class for for std::find() variants. struct growing_blocks_tag Selects the growing block size variant for std::find(). struct multiway_mergesort_exact_tag Forces parallel sorting using multiway mergesort with exact splitting at compile time. struct multiway_mergesort_sampling_tag Forces parallel sorting using multiway mergesort with splitting by sampling at compile time. struct multiway_mergesort_tag Forces parallel sorting using multiway mergesort at compile time. struct omp_loop_static_tag Recommends parallel execution using OpenMP static load-balancing at compile time. struct omp_loop_tag Recommends parallel execution using OpenMP dynamic load-balancing at compile time. struct parallel_tag Recommends parallel execution at compile time, optionally using a user-specified number of threads. struct quicksort_tag Forces parallel sorting using unbalanced quicksort at compile time. struct sampling_tag Forces parallel merging with exact splitting, at compile time. struct sequential_tag Forces sequential execution at compile time. struct unbalanced_tag Recommends parallel execution using static load-balancing at compile time.</p><h3>Typedefs</h3><pre><code>typedef unsigned short _BinIndex
Type to hold the index of a bin. typedef int64_t _CASable
Longest compare-and-swappable integer type on this platform. typedef uint64_t _SequenceIndex
Unsigned integer to index __elements. The total number of elements for each algorithm must fit into this type. typedef uint16_t _ThreadIndex
Unsigned integer to index a thread number. The maximum thread number (for each processor) must fit into this type.</code></pre><h3>Enumerations</h3><p>enum _AlgorithmStrategy { heuristic, force_sequential, force_parallel } Strategies for run-time algorithm selection: enum _FindAlgorithm { GROWING_BLOCKS, CONSTANT_SIZE_BLOCKS, EQUAL_SPLIT } Find algorithms: enum _MultiwayMergeAlgorithm { LOSER_TREE } Merging algorithms: enum _Parallelism { sequential, parallel_unbalanced, parallel_balanced, parallel_omp_loop, parallel_omp_loop_static, parallel_taskqueue } Run-time equivalents for the compile-time tags. enum _PartialSumAlgorithm { RECURSIVE, LINEAR } Partial sum algorithms: recursive, linear. enum _SortAlgorithm { MWMS, QS, QS_BALANCED } Sorting algorithms: enum _SplittingAlgorithm { SAMPLING, EXACT } Sorting/merging algorithms: sampling, __exact.</p><h3>Functions</h3><pre><code>template&lt;typename _Tp&gt; _Tp __add_omp (volatile _Tp *__ptr, _Tp __addend)
template&lt;typename _RAIter, typename _DifferenceTp&gt; void __calc_borders (_RAIter __elements, _DifferenceTp __length, _DifferenceTp *__off)
Precalculate __advances for Knuth-Morris-Pratt algorithm. template&lt;typename _Tp&gt; bool __cas_omp (volatile _Tp *__ptr, _Tp __comparand, _Tp __replacement)
template&lt;typename _Tp&gt; bool __compare_and_swap (volatile _Tp *__ptr, _Tp __comparand, _Tp __replacement)
Compare-and-swap. template&lt;typename _IIter, typename _OutputIterator&gt; _OutputIterator __copy_tail (std::pair&lt; _IIter, _IIter &gt; __b, std::pair&lt; _IIter, _IIter &gt; __e, _OutputIterator __r)
void __decode2 (_CASable __x, int &amp;__a, int &amp;__b)
Decode two integers from one gnu_parallel::_CASable. template&lt;typename _RAIter, typename _DifferenceTp&gt; void __determine_samples (_PMWMSSortingData&lt; _RAIter &gt; *__sd, _DifferenceTp __num_samples)
Select _M_samples from a sequence. _CASable __encode2 (int __a, int __b)
Encode two integers into one gnu_parallel::_CASable. template&lt;typename _DifferenceType, typename _OutputIterator&gt; _OutputIterator __equally_split (_DifferenceType __n, _ThreadIndex __num_threads, _OutputIterator __s)
function to split a sequence into parts of almost equal size. template&lt;typename _DifferenceType&gt; _DifferenceType __equally_split_point (_DifferenceType __n, _ThreadIndex __num_threads, _ThreadIndex __thread_no)
function to split a sequence into parts of almost equal size. template&lt;typename _Tp&gt; _Tp __fetch_and_add (volatile _Tp *__ptr, _Tp __addend)
Add a value to a variable, atomically. template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; std::pair&lt; _RAIter1, _RAIter2 &gt; __find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector)
Parallel std::find, switch for different algorithms. template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; std::pair&lt; _RAIter1, _RAIter2 &gt; __find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector, constant_size_blocks_tag)
Parallel std::find, constant block size variant. template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; std::pair&lt; _RAIter1, _RAIter2 &gt; __find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector, equal_split_tag)
Parallel std::find, equal splitting variant. template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; std::pair&lt; _RAIter1, _RAIter2 &gt; __find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector, growing_blocks_tag)
Parallel std::find, growing block size variant. template&lt;typename _IIter, typename _UserOp, typename _Functionality, typename _Red, typename _Result&gt; _UserOp __for_each_template_random_access (_IIter __begin, _IIter __end, _UserOp __user_op, _Functionality &amp;__functionality, _Red __reduction, _Result __reduction_start, _Result &amp;__output, typename std::iterator_traits&lt; _IIter &gt;::difference_type __bound, _Parallelism __parallelism_tag)
Chose the desired algorithm by evaluating __parallelism_tag. template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __for_each_template_random_access_ed (_RAIter __begin, _RAIter __end, _Op __o, _Fu &amp;__f, _Red __r, _Result __base, _Result &amp;__output, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __bound)
Embarrassingly parallel algorithm for random access iterators, using hand-crafted parallelization by equal splitting the work. template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __for_each_template_random_access_omp_loop (_RAIter __begin, _RAIter __end, _Op __o, _Fu &amp;__f, _Red __r, _Result __base, _Result &amp;__output, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __bound)
Embarrassingly parallel algorithm for random access iterators, using an OpenMP for loop. template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __for_each_template_random_access_omp_loop_static (_RAIter __begin, _RAIter __end, _Op __o, _Fu &amp;__f, _Red __r, _Result __base, _Result &amp;__output, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __bound)
Embarrassingly parallel algorithm for random access iterators, using an OpenMP for loop with static scheduling. template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __for_each_template_random_access_workstealing (_RAIter __begin, _RAIter __end, _Op __op, _Fu &amp;__f, _Red __r, _Result __base, _Result &amp;__output, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __bound)
Work stealing algorithm for random access iterators. _ThreadIndex __get_max_threads ()
bool __is_parallel (const _Parallelism __p)
template&lt;typename _IIter, typename _Compare&gt; bool __is_sorted (_IIter __begin, _IIter __end, _Compare __comp)
Check whether [__begin, __end) is sorted according to __comp. template&lt;typename _RAIter, typename _Compare&gt; _RAIter __median_of_three_iterators (_RAIter __a, _RAIter __b, _RAIter __c, _Compare __comp)
Compute the median of three referenced elements, according to __comp. template&lt;typename _RAIter1, typename _RAIter2, typename _OutputIterator, typename _DifferenceTp, typename _Compare&gt; _OutputIterator __merge_advance (_RAIter1 &amp;__begin1, _RAIter1 __end1, _RAIter2 &amp;__begin2, _RAIter2 __end2, _OutputIterator __target, _DifferenceTp __max_length, _Compare __comp)
Merge routine being able to merge only the __max_length smallest elements. template&lt;typename _RAIter1, typename _RAIter2, typename _OutputIterator, typename _DifferenceTp, typename _Compare&gt; _OutputIterator __merge_advance_movc (_RAIter1 &amp;__begin1, _RAIter1 __end1, _RAIter2 &amp;__begin2, _RAIter2 __end2, _OutputIterator __target, _DifferenceTp __max_length, _Compare __comp)
Merge routine being able to merge only the __max_length smallest elements. template&lt;typename _RAIter1, typename _RAIter2, typename _OutputIterator, typename _DifferenceTp, typename _Compare&gt; _OutputIterator __merge_advance_usual (_RAIter1 &amp;__begin1, _RAIter1 __end1, _RAIter2 &amp;__begin2, _RAIter2 __end2, _OutputIterator __target, _DifferenceTp __max_length, _Compare __comp)
Merge routine being able to merge only the __max_length smallest elements. template&lt;typename _RAIter1, typename _RAIter3, typename _Compare&gt; _RAIter3 __parallel_merge_advance (_RAIter1 &amp;__begin1, _RAIter1 __end1, _RAIter1 &amp;__begin2, _RAIter1 __end2, _RAIter3 __target, typename std::iterator_traits&lt; _RAIter1 &gt;::difference_type __max_length, _Compare __comp)
Parallel merge routine being able to merge only the __max_length smallest elements. template&lt;typename _RAIter1, typename _RAIter2, typename _RAIter3, typename _Compare&gt; _RAIter3 __parallel_merge_advance (_RAIter1 &amp;__begin1, _RAIter1 __end1, _RAIter2 &amp;__begin2, _RAIter2 __end2, _RAIter3 __target, typename std::iterator_traits&lt; _RAIter1 &gt;::difference_type __max_length, _Compare __comp)
Merge routine fallback to sequential in case the iterators of the two input sequences are of different type. template&lt;typename _RAIter, typename _Compare&gt; void __parallel_nth_element (_RAIter __begin, _RAIter __nth, _RAIter __end, _Compare __comp)
Parallel implementation of std::nth_element(). template&lt;typename _RAIter, typename _Compare&gt; void __parallel_partial_sort (_RAIter __begin, _RAIter __middle, _RAIter __end, _Compare __comp)
Parallel implementation of std::partial_sort(). template&lt;typename _IIter, typename _OutputIterator, typename _BinaryOperation&gt; _OutputIterator __parallel_partial_sum (_IIter __begin, _IIter __end, _OutputIterator __result, _BinaryOperation __bin_op)
Parallel partial sum front-__end. template&lt;typename _IIter, typename _OutputIterator, typename _BinaryOperation&gt; _OutputIterator __parallel_partial_sum_basecase (_IIter __begin, _IIter __end, _OutputIterator __result, _BinaryOperation __bin_op, typename std::iterator_traits&lt; _IIter &gt;::value_type __value)
Base case prefix sum routine. template&lt;typename _IIter, typename _OutputIterator, typename _BinaryOperation&gt; _OutputIterator __parallel_partial_sum_linear (_IIter __begin, _IIter __end, _OutputIterator __result, _BinaryOperation __bin_op, typename std::iterator_traits&lt; _IIter &gt;::difference_type __n)
Parallel partial sum implementation, two-phase approach, no recursion. template&lt;typename _RAIter, typename _Predicate&gt; std::iterator_traits&lt; _RAIter &gt;::difference_type __parallel_partition (_RAIter __begin, _RAIter __end, _Predicate __pred, _ThreadIndex __num_threads)
Parallel implementation of std::partition. template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __parallel_random_shuffle (_RAIter __begin, _RAIter __end, _RandomNumberGenerator __rng=_RandomNumber())
Parallel random public call. template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __parallel_random_shuffle_drs (_RAIter __begin, _RAIter __end, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __n, _ThreadIndex __num_threads, _RandomNumberGenerator &amp;__rng)
Main parallel random shuffle step. template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __parallel_random_shuffle_drs_pu (_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt; *__pus)
Random shuffle code executed by each thread. template&lt;typename _IIter, typename _OutputIterator, typename _Compare&gt; _OutputIterator __parallel_set_difference (_IIter __begin1, _IIter __end1, _IIter __begin2, _IIter __end2, _OutputIterator __result, _Compare __comp)
template&lt;typename _IIter, typename _OutputIterator, typename _Compare&gt; _OutputIterator __parallel_set_intersection (_IIter __begin1, _IIter __end1, _IIter __begin2, _IIter __end2, _OutputIterator __result, _Compare __comp)
template&lt;typename _IIter, typename _OutputIterator, typename _Operation&gt; _OutputIterator __parallel_set_operation (_IIter __begin1, _IIter __end1, _IIter __begin2, _IIter __end2, _OutputIterator __result, _Operation __op)
template&lt;typename _IIter, typename _OutputIterator, typename _Compare&gt; _OutputIterator __parallel_set_symmetric_difference (_IIter __begin1, _IIter __end1, _IIter __begin2, _IIter __end2, _OutputIterator __result, _Compare __comp)
template&lt;typename _IIter, typename _OutputIterator, typename _Compare&gt; _OutputIterator __parallel_set_union (_IIter __begin1, _IIter __end1, _IIter __begin2, _IIter __end2, _OutputIterator __result, _Compare __comp)
template&lt;bool __stable, typename _RAIter, typename _Compare, typename _Parallelism&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, _Parallelism __parallelism)
template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, balanced_quicksort_tag __parallelism)
Choose balanced quicksort for parallel sorting. template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, default_parallel_tag __parallelism)
Choose multiway mergesort with exact splitting, for parallel sorting. template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, multiway_mergesort_exact_tag __parallelism)
Choose multiway mergesort with exact splitting, for parallel sorting. template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, multiway_mergesort_sampling_tag __parallelism)
Choose multiway mergesort with splitting by sampling, for parallel sorting. template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, multiway_mergesort_tag __parallelism)
Choose multiway mergesort, splitting variant at run-time, for parallel sorting. template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, parallel_tag __parallelism)
Choose a parallel sorting algorithm. template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, quicksort_tag __parallelism)
Choose quicksort for parallel sorting. template&lt;typename _RAIter, typename _Compare&gt; void __parallel_sort_qs (_RAIter __begin, _RAIter __end, _Compare __comp, _ThreadIndex __num_threads)
Unbalanced quicksort main call. template&lt;typename _RAIter, typename _Compare&gt; void __parallel_sort_qs_conquer (_RAIter __begin, _RAIter __end, _Compare __comp, _ThreadIndex __num_threads)
Unbalanced quicksort conquer step. template&lt;typename _RAIter, typename _Compare&gt; std::iterator_traits&lt; _RAIter &gt;::difference_type __parallel_sort_qs_divide (_RAIter __begin, _RAIter __end, _Compare __comp, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __pivot_rank, typename std::iterator_traits&lt; _RAIter &gt;::difference_type __num_samples, _ThreadIndex __num_threads)
Unbalanced quicksort divide step. template&lt;typename _RAIter, typename _Compare&gt; void __parallel_sort_qsb (_RAIter __begin, _RAIter __end, _Compare __comp, _ThreadIndex __num_threads)
Top-level quicksort routine. template&lt;typename _IIter, class _OutputIterator&gt; _OutputIterator __parallel_unique_copy (_IIter __first, _IIter __last, _OutputIterator __result)
Parallel std::unique_copy(), without explicit equality predicate. template&lt;typename _IIter, class _OutputIterator, class _BinaryPredicate&gt; _OutputIterator __parallel_unique_copy (_IIter __first, _IIter __last, _OutputIterator __result, _BinaryPredicate __binary_pred)
Parallel std::unique_copy(), w/__o explicit equality predicate. template&lt;typename _RAIter, typename _Compare&gt; void __qsb_conquer (_QSBThreadLocal&lt; _RAIter &gt; **__tls, _RAIter __begin, _RAIter __end, _Compare __comp, _ThreadIndex __iam, _ThreadIndex __num_threads, bool __parent_wait)
Quicksort conquer step. template&lt;typename _RAIter, typename _Compare&gt; std::iterator_traits&lt; _RAIter &gt;::difference_type __qsb_divide (_RAIter __begin, _RAIter __end, _Compare __comp, _ThreadIndex __num_threads)
Balanced quicksort divide step. template&lt;typename _RAIter, typename _Compare&gt; void __qsb_local_sort_with_helping (_QSBThreadLocal&lt; _RAIter &gt; **__tls, _Compare &amp;__comp, _ThreadIndex __iam, bool __wait)
Quicksort step doing load-balanced local sort. template&lt;typename _RandomNumberGenerator&gt; int __random_number_pow2 (int __logp, _RandomNumberGenerator &amp;__rng)
Generate a random number in [0,2^__logp). template&lt;typename _Size&gt; _Size __rd_log2 (_Size __n)
Calculates the rounded-down logarithm of __n for base 2. template&lt;typename _Tp&gt; _Tp __round_up_to_pow2 (_Tp __x)
Round up to the next greater power of 2. template&lt;typename __RAIter1, typename __RAIter2, typename _Pred&gt; __RAIter1 __search_template (__RAIter1 __begin1, __RAIter1 __end1, __RAIter2 __begin2, __RAIter2 __end2, _Pred __pred)
Parallel std::search. template&lt;bool __stable, bool __sentinels, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __sequential_multiway_merge (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename std::iterator_traits&lt; typename std::iterator_traits&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp;__sentinel, _DifferenceTp __length, _Compare __comp)
Sequential multi-way merging switch. template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __sequential_random_shuffle (_RAIter __begin, _RAIter __end, _RandomNumberGenerator &amp;__rng)
Sequential cache-efficient random shuffle. template&lt;typename _IIter&gt; void __shrink (std::vector&lt; _IIter &gt; &amp;__os_starts, size_t &amp;__count_to_two, size_t &amp;__range_length)
Combines two ranges into one and thus halves the number of ranges. template&lt;typename _IIter&gt; void __shrink_and_double (std::vector&lt; _IIter &gt; &amp;__os_starts, size_t &amp;__count_to_two, size_t &amp;__range_length, const bool __make_twice)
Shrinks and doubles the ranges. void __yield ()
Yield control to another thread, without waiting for the end of the time slice. template&lt;typename _IIter, typename _FunctorType&gt; size_t list_partition (const _IIter __begin, const _IIter __end, _IIter *__starts, size_t *__lengths, const int __num_parts, _FunctorType &amp;__f, int __oversampling=0)
Splits a sequence given by input iterators into parts of almost equal size. template&lt;typename _Tp&gt; const _Tp &amp; max (const _Tp &amp;__a, const _Tp &amp;__b)
Equivalent to std::max. template&lt;typename _Tp&gt; const _Tp &amp; min (const _Tp &amp;__a, const _Tp &amp;__b)
Equivalent to std::min. template&lt;typename _RanSeqs, typename _RankType, typename _RankIterator, typename _Compare&gt; void multiseq_partition (_RanSeqs __begin_seqs, _RanSeqs __end_seqs, _RankType __rank, _RankIterator __begin_offsets, _Compare __comp=std::less&lt; typename std::iterator_traits&lt; typename std::iterator_traits&lt; _RanSeqs &gt;::value_type::first_type &gt;::value_type &gt;())
Splits several sorted sequences at a certain global __rank, resulting in a splitting point for each sequence. The sequences are passed via a sequence of random-access iterator pairs, none of the sequences may be empty. If there are several equal elements across the split, the ones on the __left side will be chosen from sequences with smaller number. template&lt;typename _Tp, typename _RanSeqs, typename _RankType, typename _Compare&gt; _Tp multiseq_selection (_RanSeqs __begin_seqs, _RanSeqs __end_seqs, _RankType __rank, _RankType &amp;__offset, _Compare __comp=std::less&lt; _Tp &gt;())
Selects the element at a certain global __rank from several sorted sequences. template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::exact_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::sampling_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::sequential_tag)
Multiway Merge Frontend. template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, default_parallel_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, parallel_tag __tag=parallel_tag(0))
template&lt;template&lt; typename _RAI, typename _Cp &gt; class iterator, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 multiway_merge_3_variant (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)
Highly efficient 3-way merging procedure. template&lt;template&lt; typename _RAI, typename _Cp &gt; class iterator, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 multiway_merge_4_variant (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)
Highly efficient 4-way merging procedure. template&lt;bool __stable, typename _RAIterIterator, typename _Compare, typename _DifferenceType&gt; void multiway_merge_exact_splitting (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _DifferenceType __length, _DifferenceType __total_length, _Compare __comp, std::vector&lt; std::pair&lt; _DifferenceType, _DifferenceType &gt; &gt; *__pieces)
Exact splitting for parallel multiway-merge routine. template&lt;typename _LT, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 multiway_merge_loser_tree (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)
Multi-way merging procedure for a high branching factor, guarded case. template&lt;typename _UnguardedLoserTree, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 multiway_merge_loser_tree_sentinel (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename std::iterator_traits&lt; typename std::iterator_traits&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp;__sentinel, _DifferenceTp __length, _Compare __comp)
Multi-way merging procedure for a high branching factor, requiring sentinels to exist. template&lt;typename _LT, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 multiway_merge_loser_tree_unguarded (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename std::iterator_traits&lt; typename std::iterator_traits&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp;__sentinel, _DifferenceTp __length, _Compare __comp)
Multi-way merging procedure for a high branching factor, unguarded case. template&lt;bool __stable, typename _RAIterIterator, typename _Compare, typename _DifferenceType&gt; void multiway_merge_sampling_splitting (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _DifferenceType __length, _DifferenceType __total_length, _Compare __comp, std::vector&lt; std::pair&lt; _DifferenceType, _DifferenceType &gt; &gt; *__pieces)
Sampling based splitting for parallel multiway-merge routine. template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::exact_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::sequential_tag)
Multiway Merge Frontend. template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, default_parallel_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, parallel_tag __tag=parallel_tag(0))
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, sampling_tag __tag)
template&lt;bool __stable, bool __sentinels, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Splitter, typename _Compare&gt; _RAIter3 parallel_multiway_merge (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _Splitter __splitter, _DifferenceTp __length, _Compare __comp, _ThreadIndex __num_threads)
Parallel multi-way merge routine. template&lt;bool __stable, bool __exact, typename _RAIter, typename _Compare&gt; void parallel_sort_mwms (_RAIter __begin, _RAIter __end, _Compare __comp, _ThreadIndex __num_threads)
PMWMS main call. template&lt;bool __stable, bool __exact, typename _RAIter, typename _Compare&gt; void parallel_sort_mwms_pu (_PMWMSSortingData&lt; _RAIter &gt; *__sd, _Compare &amp;__comp)
PMWMS code executed by each thread. template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::exact_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::sequential_tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, default_parallel_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, parallel_tag __tag=parallel_tag(0))
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, sampling_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::exact_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, __gnu_parallel::sequential_tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, default_parallel_tag __tag)
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, parallel_tag __tag=parallel_tag(0))
template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut stable_multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, sampling_tag __tag)</code></pre><h3>Variables</h3><p>static const int _CASable_bits Number of bits of _CASable. static const _CASable _CASable_mask _CASable with the right half of bits set to 1.</p><h2>Detailed Description</h2>
<p>GNU parallel code for public use.</p> <h2>Typedef Documentation</h2> <h3>typedef unsigned short <b>__gnu_parallel::_BinIndex</b></h3>
<p>Type to hold the index of a bin. Since many variables of this type are allocated, it should be chosen as small as possible.</p> <h3>typedef int64_t <b>__gnu_parallel::_CASable</b></h3>
<p>Longest compare-and-swappable integer type on this platform.</p> <h3>typedef uint64_t <b>__gnu_parallel::_SequenceIndex</b></h3>
<p>Unsigned integer to index __elements. The total number of elements for each algorithm must fit into this type.</p> <h3>typedef uint16_t <b>__gnu_parallel::_ThreadIndex</b></h3>
<p>Unsigned integer to index a thread number. The maximum thread number (for each processor) must fit into this type.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>__gnu_parallel::_AlgorithmStrategy</b></h3>
<p>Strategies for run-time algorithm selection:</p> <h3>enum <b>__gnu_parallel::_FindAlgorithm</b></h3>
<p>Find algorithms:</p> <h3>enum <b>__gnu_parallel::_MultiwayMergeAlgorithm</b></h3>
<p>Merging algorithms:</p> <h3>enum <b>__gnu_parallel::_Parallelism</b></h3>
<p>Run-time equivalents for the compile-time tags.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>sequential </i></b></dt> 
<dd>Not parallel.</dd> 
<dt><b><i>parallel_unbalanced </i></b></dt> 
<dd>Parallel unbalanced (equal-sized chunks).</dd> 
<dt><b><i>parallel_balanced </i></b></dt> 
<dd>Parallel balanced (work-stealing).</dd> 
<dt><b><i>parallel_omp_loop </i></b></dt> 
<dd>Parallel with OpenMP dynamic load-balancing.</dd> 
<dt><b><i>parallel_omp_loop_static </i></b></dt> 
<dd>Parallel with OpenMP static load-balancing.</dd> 
<dt><b><i>parallel_taskqueue </i></b></dt> 
<dd>Parallel with OpenMP taskqueue construct.</dd>
</dl> <h3>enum <b>__gnu_parallel::_PartialSumAlgorithm</b></h3>
<p>Partial sum algorithms: recursive, linear.</p> <h3>enum <b>__gnu_parallel::_SortAlgorithm</b></h3>
<p>Sorting algorithms:</p> <h3>enum <b>__gnu_parallel::_SplittingAlgorithm</b></h3>
<p>Sorting/merging algorithms: sampling, __exact.</p> <h2>Function Documentation</h2> <h3>template&lt;typename _RAIter, typename _DifferenceTp&gt; void __gnu_parallel::__calc_borders (_RAIter __elements, _DifferenceTp __length, _DifferenceTp * __off)</h3>
<p>Precalculate __advances for Knuth-Morris-Pratt algorithm.</p>
<p><b>Parameters</b></p>
<p><i>__elements</i> Begin iterator of sequence to search for.
<br/>
<i>__length</i> Length of sequence to search for.
<br/>
<i>__off</i> Returned __offsets.</p>
<p>Referenced by <b>__search_template()</b>.</p> <h3>template&lt;typename _Tp&gt; bool __gnu_parallel::__compare_and_swap (volatile _Tp * __ptr, _Tp __comparand, _Tp __replacement) [inline]</h3>
<p>Compare-and-swap. Compare *__ptr and __comparand. If equal, let *__ptr=__replacement and return true, return false otherwise.</p>

<p><b>Parameters</b></p>
<p><i>__ptr</i> Pointer to signed integer.
<br/>
<i>__comparand</i> Compare value.
<br/>
<i>__replacement</i> Replacement value.</p>
<p>Referenced by <b>__parallel_partition()</b>, <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::pop_back()</b>, and <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::pop_front()</b>.</p> <h3>void __gnu_parallel::__decode2 (<b>_CASable</b> __x, int &amp; __a, int &amp; __b) [inline]</h3>
<p>Decode two integers from one gnu_parallel::_CASable.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> __gnu_parallel::_CASable to decode integers from.
<br/>
<i>__a</i> First integer, to be decoded from the most-significant _CASable_bits/2 bits of __x.
<br/>
<i>__b</i> Second integer, to be encoded in the least-significant _CASable_bits/2 bits of __x.</p>
<p><b>See also</b></p>
<p>__encode2</p>
<p>References <b>_CASable_bits</b>, and <b>_CASable_mask</b>.</p>
<p>Referenced by <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::pop_back()</b>, <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::pop_front()</b>, and <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::push_front()</b>.</p> <h3>template&lt;typename _RAIter, typename _DifferenceTp&gt; void __gnu_parallel::__determine_samples (<b>_PMWMSSortingData</b>&lt; _RAIter &gt; * __sd, _DifferenceTp __num_samples)</h3>
<p>Select _M_samples from a sequence.</p>
<p><b>Parameters</b></p>
<p><i>__sd</i> Pointer to algorithm data. _Result will be placed in __sd-&gt;_M_samples.
<br/>
<i>__num_samples</i> Number of _M_samples to select.</p>
<p>References <b>__equally_split()</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_samples</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_source</b>, and <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_starts</b>.</p> <h3><b>_CASable</b> __gnu_parallel::__encode2 (int __a, int __b) [inline]</h3>
<p>Encode two integers into one gnu_parallel::_CASable.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> First integer, to be encoded in the most-significant _CASable_bits/2 bits.
<br/>
<i>__b</i> Second integer, to be encoded in the least-significant _CASable_bits/2 bits.</p>
<p><b>Returns</b></p>
<p>value encoding __a and __b.</p>
<p><b>See also</b></p>
<p>__decode2</p>
<p>References <b>_CASable_bits</b>.</p>
<p>Referenced by <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::_RestrictedBoundedConcurrentQueue()</b>, <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::pop_back()</b>, <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::pop_front()</b>, and <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::push_front()</b>.</p> <h3>template&lt;typename _DifferenceType, typename _OutputIterator&gt; _OutputIterator __gnu_parallel::__equally_split (_DifferenceType __n, <b>_ThreadIndex</b> __num_threads, _OutputIterator __s)</h3>
<p>function to split a sequence into parts of almost equal size. The resulting sequence __s of length __num_threads+1 contains the splitting positions when splitting the range [0,__n) into parts of almost equal size (plus minus 1). The first entry is 0, the last one n. There may result empty parts.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements
<br/>
<i>__num_threads</i> Number of parts
<br/>
<i>__s</i> Splitters</p>
<p><b>Returns</b></p>
<p>End of __splitter sequence, i.e. __s+__num_threads+1</p>
<p>Referenced by <b>__determine_samples()</b>, <b>__find_template()</b>, <b>__parallel_partial_sum_linear()</b>, <b>__parallel_unique_copy()</b>, <b>__search_template()</b>, and <b>multiway_merge_exact_splitting()</b>.</p> <h3>template&lt;typename _DifferenceType&gt; _DifferenceType __gnu_parallel::__equally_split_point (_DifferenceType __n, <b>_ThreadIndex</b> __num_threads, <b>_ThreadIndex</b> __thread_no)</h3>
<p>function to split a sequence into parts of almost equal size. Returns the position of the splitting point between thread number __thread_no (included) and thread number __thread_no+1 (excluded).</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements
<br/>
<i>__num_threads</i> Number of parts
<br/>
<i>__thread_no</i> Number of threads</p>
<p><b>Returns</b></p>
<p>splitting point</p>
<p>Referenced by <b>__for_each_template_random_access_ed()</b>.</p> <h3>template&lt;typename _Tp&gt; _Tp __gnu_parallel::__fetch_and_add (volatile _Tp * __ptr, _Tp __addend) [inline]</h3>
<p>Add a value to a variable, atomically.</p>
<p><b>Parameters</b></p>
<p><i>__ptr</i> Pointer to a signed integer.
<br/>
<i>__addend</i> Value to add.</p>
<p>Referenced by <b>__find_template()</b>, <b>__for_each_template_random_access_workstealing()</b>, <b>__parallel_partition()</b>, and <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;::push_front()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; <b>std::pair</b>&lt; _RAIter1, _RAIter2 &gt; __gnu_parallel::__find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector) [inline]</h3>
<p>Parallel std::find, switch for different algorithms.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence. Must have same length as first sequence.
<br/>
<i>__pred</i> Find predicate.
<br/>
<i>__selector</i> _Functionality (e. g. std::find_if(), std::equal(),...)</p>
<p><b>Returns</b></p>
<p>Place of finding in both sequences.</p>
<p>References <b>__find_template()</b>, <b>__gnu_parallel::_Settings::get()</b>, and <b>std::make_pair()</b>.</p>
<p>Referenced by <b>__find_template()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; <b>std::pair</b>&lt; _RAIter1, _RAIter2 &gt; __gnu_parallel::__find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector, <b>constant_size_blocks_tag</b> )</h3>
<p>Parallel std::find, constant block size variant.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence. Second __sequence must have same length as first sequence.
<br/>
<i>__pred</i> Find predicate.
<br/>
<i>__selector</i> _Functionality (e. g. std::find_if(), std::equal(),...)</p>
<p><b>Returns</b></p>
<p>Place of finding in both sequences.</p>
<p><b>See also</b></p>
<p>__gnu_parallel::_Settings::find_sequential_search_size</p>
<p>__gnu_parallel::_Settings::find_block_size There are two main differences between the growing blocks and the constant-size blocks variants.</p>
<dl> 
<dt>1.</dt> 
<dd>For GB, the block size grows; for CSB, the block size is fixed.</dd> 
<dt>2.</dt> 
<dd>For GB, the blocks are allocated dynamically; for CSB, the blocks are allocated in a predetermined manner, namely spacial round-robin.</dd>
</dl> <p>References <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_Settings::find_initial_block_size</b>, <b>__gnu_parallel::_Settings::find_sequential_search_size</b>, <b>std::pair&lt; _T1, _T2 &gt;::first</b>, <b>__gnu_parallel::_Settings::get()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; <b>std::pair</b>&lt; _RAIter1, _RAIter2 &gt; __gnu_parallel::__find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector, <b>equal_split_tag</b> )</h3>
<p>Parallel std::find, equal splitting variant.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence. Second __sequence must have same length as first sequence.
<br/>
<i>__pred</i> Find predicate.
<br/>
<i>__selector</i> _Functionality (e. g. std::find_if(), std::equal(),...)</p>
<p><b>Returns</b></p>
<p>Place of finding in both sequences.</p>
<p>References <b>__equally_split()</b>, and <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _Pred, typename _Selector&gt; <b>std::pair</b>&lt; _RAIter1, _RAIter2 &gt; __gnu_parallel::__find_template (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred, _Selector __selector, <b>growing_blocks_tag</b> )</h3>
<p>Parallel std::find, growing block size variant.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence. Second __sequence must have same length as first sequence.
<br/>
<i>__pred</i> Find predicate.
<br/>
<i>__selector</i> _Functionality (e. g. std::find_if(), std::equal(),...)</p>
<p><b>Returns</b></p>
<p>Place of finding in both sequences.</p>
<p><b>See also</b></p>
<p>__gnu_parallel::_Settings::find_sequential_search_size</p>
<p>__gnu_parallel::_Settings::find_scale_factor</p> <p>There are two main differences between the growing blocks and the constant-size blocks variants.</p>
<dl> 
<dt>1.</dt> 
<dd>For GB, the block size grows; for CSB, the block size is fixed.</dd> 
<dt>2.</dt> 
<dd>For GB, the blocks are allocated dynamically; for CSB, the blocks are allocated in a predetermined manner, namely spacial round-robin.</dd>
</dl>
<p>References <b>__fetch_and_add()</b>, <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_Settings::find_scale_factor</b>, <b>__gnu_parallel::_Settings::find_sequential_search_size</b>, <b>std::pair&lt; _T1, _T2 &gt;::first</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::max()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _IIter, typename _UserOp, typename _Functionality, typename _Red, typename _Result&gt; _UserOp __gnu_parallel::__for_each_template_random_access (_IIter __begin, _IIter __end, _UserOp __user_op, _Functionality &amp; __functionality, _Red __reduction, _Result __reduction_start, _Result &amp; __output, typename <b>std::iterator_traits</b>&lt; _IIter &gt;::difference_type __bound, <b>_Parallelism</b> __parallelism_tag)</h3>
<p>Chose the desired algorithm by evaluating __parallelism_tag.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__user_op</i> A user-specified functor (comparator, predicate, associative operator,...)
<br/>
<i>__functionality</i> functor to <i>process</i> an element with __user_op (depends on desired functionality, e. g. accumulate, for_each,...
<br/>
<i>__reduction</i> Reduction functor.
<br/>
<i>__reduction_start</i> Initial value for reduction.
<br/>
<i>__output</i> Output iterator.
<br/>
<i>__bound</i> Maximum number of elements processed.
<br/>
<i>__parallelism_tag</i> Parallelization method</p>
<p>References <b>__for_each_template_random_access_ed()</b>, <b>__for_each_template_random_access_omp_loop()</b>, <b>__for_each_template_random_access_workstealing()</b>, <b>parallel_omp_loop</b>, <b>parallel_omp_loop_static</b>, and <b>parallel_unbalanced</b>.</p> <h3>template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __gnu_parallel::__for_each_template_random_access_ed (_RAIter __begin, _RAIter __end, _Op __o, _Fu &amp; __f, _Red __r, _Result __base, _Result &amp; __output, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __bound)</h3>
<p>Embarrassingly parallel algorithm for random access iterators, using hand-crafted parallelization by equal splitting the work.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of element sequence.
<br/>
<i>__end</i> End iterator of element sequence.
<br/>
<i>__o</i> User-supplied functor (comparator, predicate, adding functor, ...)
<br/>
<i>__f</i> Functor to &quot;process&quot; an element with __op (depends on desired functionality, e. g. for std::for_each(), ...).
<br/>
<i>__r</i> Functor to &quot;add&quot; a single __result to the already processed elements (depends on functionality).
<br/>
<i>__base</i> Base value for reduction.
<br/>
<i>__output</i> Pointer to position where final result is written to
<br/>
<i>__bound</i> Maximum number of elements processed (e. g. for std::count_n()).</p>
<p><b>Returns</b></p>
<p>User-supplied functor (that may contain a part of the result).</p>
<p>References <b>__equally_split_point()</b>, and <b>min()</b>.</p>
<p>Referenced by <b>__for_each_template_random_access()</b>.</p> <h3>template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __gnu_parallel::__for_each_template_random_access_omp_loop (_RAIter __begin, _RAIter __end, _Op __o, _Fu &amp; __f, _Red __r, _Result __base, _Result &amp; __output, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __bound)</h3>
<p>Embarrassingly parallel algorithm for random access iterators, using an OpenMP for loop.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of element sequence.
<br/>
<i>__end</i> End iterator of element sequence.
<br/>
<i>__o</i> User-supplied functor (comparator, predicate, adding functor, etc.).
<br/>
<i>__f</i> Functor to <i>process</i> an element with __op (depends on desired functionality, e. g. for std::for_each(), ...).
<br/>
<i>__r</i> Functor to <i>add</i> a single __result to the already processed elements (depends on functionality).
<br/>
<i>__base</i> Base value for reduction.
<br/>
<i>__output</i> Pointer to position where final result is written to
<br/>
<i>__bound</i> Maximum number of elements processed (e. g. for std::count_n()).</p>
<p><b>Returns</b></p>
<p>User-supplied functor (that may contain a part of the result).</p>
<p>References <b>min()</b>.</p>
<p>Referenced by <b>__for_each_template_random_access()</b>.</p> <h3>template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __gnu_parallel::__for_each_template_random_access_omp_loop_static (_RAIter __begin, _RAIter __end, _Op __o, _Fu &amp; __f, _Red __r, _Result __base, _Result &amp; __output, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __bound)</h3>
<p>Embarrassingly parallel algorithm for random access iterators, using an OpenMP for loop with static scheduling.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of element sequence.
<br/>
<i>__end</i> End iterator of element sequence.
<br/>
<i>__o</i> User-supplied functor (comparator, predicate, adding functor, ...).
<br/>
<i>__f</i> Functor to <i>process</i> an element with __op (depends on desired functionality, e. g. for std::for_each(), ...).
<br/>
<i>__r</i> Functor to <i>add</i> a single __result to the already processed __elements (depends on functionality).
<br/>
<i>__base</i> Base value for reduction.
<br/>
<i>__output</i> Pointer to position where final result is written to
<br/>
<i>__bound</i> Maximum number of elements processed (e. g. for std::count_n()).</p>
<p><b>Returns</b></p>
<p>User-supplied functor (that may contain a part of the result).</p>
<p>References <b>std::min()</b>.</p> <h3>template&lt;typename _RAIter, typename _Op, typename _Fu, typename _Red, typename _Result&gt; _Op __gnu_parallel::__for_each_template_random_access_workstealing (_RAIter __begin, _RAIter __end, _Op __op, _Fu &amp; __f, _Red __r, _Result __base, _Result &amp; __output, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __bound)</h3>
<p>Work stealing algorithm for random access iterators. Uses O(1) additional memory. Synchronization at job lists is done with atomic operations.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of element sequence.
<br/>
<i>__end</i> End iterator of element sequence.
<br/>
<i>__op</i> User-supplied functor (comparator, predicate, adding functor, ...).
<br/>
<i>__f</i> Functor to <i>process</i> an element with __op (depends on desired functionality, e. g. for std::for_each(), ...).
<br/>
<i>__r</i> Functor to <i>add</i> a single __result to the already processed elements (depends on functionality).
<br/>
<i>__base</i> Base value for reduction.
<br/>
<i>__output</i> Pointer to position where final result is written to
<br/>
<i>__bound</i> Maximum number of elements processed (e. g. for std::count_n()).</p>
<p><b>Returns</b></p>
<p>User-supplied functor (that may contain a part of the result).</p>
<p>References <b>__fetch_and_add()</b>, <b>__yield()</b>, <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_Job&lt; _DifferenceTp &gt;::_M_first</b>, <b>__gnu_parallel::_Job&lt; _DifferenceTp &gt;::_M_last</b>, <b>__gnu_parallel::_Job&lt; _DifferenceTp &gt;::_M_load</b>, <b>__gnu_parallel::_Settings::cache_line_size</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>max()</b>, and <b>min()</b>.</p>
<p>Referenced by <b>__for_each_template_random_access()</b>.</p> <h3>template&lt;typename _IIter, typename _Compare&gt; bool __gnu_parallel::__is_sorted (_IIter __begin, _IIter __end, _Compare __comp)</h3>
<p>Check whether [__begin, __end) is sorted according to __comp.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Returns</b></p>
<p>true if sorted, false otherwise.</p>
<p>Referenced by <b>__sequential_multiway_merge()</b>, <b>multiway_merge_loser_tree_sentinel()</b>, and <b>parallel_multiway_merge()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; _RAIter __gnu_parallel::__median_of_three_iterators (_RAIter __a, _RAIter __b, _RAIter __c, _Compare __comp)</h3>
<p>Compute the median of three referenced elements, according to __comp.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> First iterator.
<br/>
<i>__b</i> Second iterator.
<br/>
<i>__c</i> Third iterator.
<br/>
<i>__comp</i> Comparator.</p>
<p>Referenced by <b>__qsb_divide()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _OutputIterator, typename _DifferenceTp, typename _Compare&gt; _OutputIterator __gnu_parallel::__merge_advance (_RAIter1 &amp; __begin1, _RAIter1 __end1, _RAIter2 &amp; __begin2, _RAIter2 __end2, _OutputIterator __target, _DifferenceTp __max_length, _Compare __comp) [inline]</h3>
<p>Merge routine being able to merge only the __max_length smallest elements. The __begin iterators are advanced accordingly, they might not reach __end, in contrast to the usual variant. Static switch on whether to use the conditional-move variant.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__end2</i> End iterator of second sequence.
<br/>
<i>__target</i> Target begin iterator.
<br/>
<i>__max_length</i> Maximum number of elements to merge.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Returns</b></p>
<p>Output end iterator.</p>
<p>References <b>__merge_advance_movc()</b>, and <b>_GLIBCXX_CALL</b>.</p>
<p>Referenced by <b>__parallel_merge_advance()</b>, and <b>__sequential_multiway_merge()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _OutputIterator, typename _DifferenceTp, typename _Compare&gt; _OutputIterator __gnu_parallel::__merge_advance_movc (_RAIter1 &amp; __begin1, _RAIter1 __end1, _RAIter2 &amp; __begin2, _RAIter2 __end2, _OutputIterator __target, _DifferenceTp __max_length, _Compare __comp)</h3>
<p>Merge routine being able to merge only the __max_length smallest elements. The __begin iterators are advanced accordingly, they might not reach __end, in contrast to the usual variant. Specially designed code should allow the compiler to generate conditional moves instead of branches.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__end2</i> End iterator of second sequence.
<br/>
<i>__target</i> Target begin iterator.
<br/>
<i>__max_length</i> Maximum number of elements to merge.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Returns</b></p>
<p>Output end iterator.</p>
<p>Referenced by <b>__merge_advance()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _OutputIterator, typename _DifferenceTp, typename _Compare&gt; _OutputIterator __gnu_parallel::__merge_advance_usual (_RAIter1 &amp; __begin1, _RAIter1 __end1, _RAIter2 &amp; __begin2, _RAIter2 __end2, _OutputIterator __target, _DifferenceTp __max_length, _Compare __comp)</h3>
<p>Merge routine being able to merge only the __max_length smallest elements. The __begin iterators are advanced accordingly, they might not reach __end, in contrast to the usual variant.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__end2</i> End iterator of second sequence.
<br/>
<i>__target</i> Target begin iterator.
<br/>
<i>__max_length</i> Maximum number of elements to merge.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Returns</b></p>
<p>Output end iterator.</p> <h3>template&lt;typename _RAIter1, typename _RAIter3, typename _Compare&gt; _RAIter3 __gnu_parallel::__parallel_merge_advance (_RAIter1 &amp; __begin1, _RAIter1 __end1, _RAIter1 &amp; __begin2, _RAIter1 __end2, _RAIter3 __target, typename <b>std::iterator_traits</b>&lt; _RAIter1 &gt;::difference_type __max_length, _Compare __comp) [inline]</h3>
<p>Parallel merge routine being able to merge only the __max_length smallest elements. The __begin iterators are advanced accordingly, they might not reach __end, in contrast to the usual variant. The functionality is projected onto parallel_multiway_merge.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__end2</i> End iterator of second sequence.
<br/>
<i>__target</i> Target begin iterator.
<br/>
<i>__max_length</i> Maximum number of elements to merge.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Returns</b></p>
<p>Output end iterator.</p>
<p>References <b>std::make_pair()</b>, <b>multiway_merge_exact_splitting()</b>, and <b>parallel_multiway_merge()</b>.</p> <h3>template&lt;typename _RAIter1, typename _RAIter2, typename _RAIter3, typename _Compare&gt; _RAIter3 __gnu_parallel::__parallel_merge_advance (_RAIter1 &amp; __begin1, _RAIter1 __end1, _RAIter2 &amp; __begin2, _RAIter2 __end2, _RAIter3 __target, typename <b>std::iterator_traits</b>&lt; _RAIter1 &gt;::difference_type __max_length, _Compare __comp) [inline]</h3>
<p>Merge routine fallback to sequential in case the iterators of the two input sequences are of different type.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__end2</i> End iterator of second sequence.
<br/>
<i>__target</i> Target begin iterator.
<br/>
<i>__max_length</i> Maximum number of elements to merge.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Returns</b></p>
<p>Output end iterator.</p>
<p>References <b>__merge_advance()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_nth_element (_RAIter __begin, _RAIter __nth, _RAIter __end, _Compare __comp)</h3>
<p>Parallel implementation of std::nth_element().</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__nth</i> _Iterator of element that must be in position afterwards.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p>References <b>__parallel_partition()</b>, <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::max()</b>, <b>__gnu_parallel::_Settings::nth_element_minimal_n</b>, and <b>__gnu_parallel::_Settings::partition_minimal_n</b>.</p>
<p>Referenced by <b>__parallel_partial_sort()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_partial_sort (_RAIter __begin, _RAIter __middle, _RAIter __end, _Compare __comp)</h3>
<p>Parallel implementation of std::partial_sort().</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__middle</i> Sort until this position.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p>References <b>__parallel_nth_element()</b>.</p> <h3>template&lt;typename _IIter, typename _OutputIterator, typename _BinaryOperation&gt; _OutputIterator __gnu_parallel::__parallel_partial_sum (_IIter __begin, _IIter __end, _OutputIterator __result, _BinaryOperation __bin_op)</h3>
<p>Parallel partial sum front-__end.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__result</i> Begin iterator of output sequence.
<br/>
<i>__bin_op</i> Associative binary function.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>__parallel_partial_sum_linear()</b>, <b>_GLIBCXX_CALL</b>, and <b>__gnu_parallel::_Settings::get()</b>.</p> <h3>template&lt;typename _IIter, typename _OutputIterator, typename _BinaryOperation&gt; _OutputIterator __gnu_parallel::__parallel_partial_sum_basecase (_IIter __begin, _IIter __end, _OutputIterator __result, _BinaryOperation __bin_op, typename <b>std::iterator_traits</b>&lt; _IIter &gt;::value_type __value)</h3>
<p>Base case prefix sum routine.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__result</i> Begin iterator of output sequence.
<br/>
<i>__bin_op</i> Associative binary function.
<br/>
<i>__value</i> Start value. Must be passed since the neutral element is unknown in general.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>Referenced by <b>__parallel_partial_sum_linear()</b>.</p> <h3>template&lt;typename _IIter, typename _OutputIterator, typename _BinaryOperation&gt; _OutputIterator __gnu_parallel::__parallel_partial_sum_linear (_IIter __begin, _IIter __end, _OutputIterator __result, _BinaryOperation __bin_op, typename <b>std::iterator_traits</b>&lt; _IIter &gt;::difference_type __n)</h3>
<p>Parallel partial sum implementation, two-phase approach, no recursion.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__result</i> Begin iterator of output sequence.
<br/>
<i>__bin_op</i> Associative binary function.
<br/>
<i>__n</i> Length of sequence.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>__equally_split()</b>, <b>__parallel_partial_sum_basecase()</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::max()</b>, <b>std::min()</b>, and <b>__gnu_parallel::_Settings::partial_sum_dilation</b>.</p>
<p>Referenced by <b>__parallel_partial_sum()</b>.</p> <h3>template&lt;typename _RAIter, typename _Predicate&gt; <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __gnu_parallel::__parallel_partition (_RAIter __begin, _RAIter __end, _Predicate __pred, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Parallel implementation of std::partition.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence to split.
<br/>
<i>__end</i> End iterator of input sequence to split.
<br/>
<i>__pred</i> Partition predicate, possibly including some kind of pivot.
<br/>
<i>__num_threads</i> Maximum number of threads to use for this task.</p>
<p><b>Returns</b></p>
<p>Number of elements not fulfilling the predicate.</p>
<p>References <b>__compare_and_swap()</b>, <b>__fetch_and_add()</b>, <b>_GLIBCXX_CALL</b>, <b>_GLIBCXX_VOLATILE</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::max()</b>, <b>__gnu_parallel::_Settings::partition_chunk_share</b>, and <b>__gnu_parallel::_Settings::partition_chunk_size</b>.</p>
<p>Referenced by <b>__parallel_nth_element()</b>, <b>__parallel_sort_qs_divide()</b>, and <b>__qsb_divide()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __gnu_parallel::__parallel_random_shuffle (_RAIter __begin, _RAIter __end, _RandomNumberGenerator __rng = <b>_RandomNumber</b>()<b>)</b> [inline]<b></b></h3>
<p>Parallel random public call.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__rng</i> Random number generator to use.</p>
<p>References <b>__parallel_random_shuffle_drs()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __gnu_parallel::__parallel_random_shuffle_drs (_RAIter __begin, _RAIter __end, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __n, <b>_ThreadIndex</b> __num_threads, _RandomNumberGenerator &amp; __rng)</h3>
<p>Main parallel random shuffle step.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__n</i> Length of sequence.
<br/>
<i>__num_threads</i> Number of threads to use.
<br/>
<i>__rng</i> Random number generator to use.</p>
<p>References <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::__bins_end</b>, <b>__parallel_random_shuffle_drs_pu()</b>, <b>__rd_log2()</b>, <b>__round_up_to_pow2()</b>, <b>__sequential_random_shuffle()</b>, <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_bin_proc</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_bins_begin</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_dist</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_num_bins</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_num_bits</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_num_threads</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_sd</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_seed</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_starts</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_temporaries</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>__gnu_parallel::_Settings::L2_cache_size</b>, <b>std::max()</b>, <b>std::numeric_limits&lt; _Tp &gt;::max()</b>, <b>std::min()</b>, and <b>__gnu_parallel::_Settings::TLB_size</b>.</p>
<p>Referenced by <b>__parallel_random_shuffle()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __gnu_parallel::__parallel_random_shuffle_drs_pu (<b>_DRSSorterPU</b>&lt; _RAIter, _RandomNumberGenerator &gt; * __pus)</h3>
<p>Random shuffle code executed by each thread.</p>
<p><b>Parameters</b></p>
<p><i>__pus</i> Array of thread-local data records.</p>
<p>References <b>__random_number_pow2()</b>, <b>__sequential_random_shuffle()</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_bin_proc</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_bins_begin</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_dist</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_num_bins</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_num_bits</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_num_threads</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_sd</b>, <b>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;::_M_seed</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_source</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_starts</b>, <b>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;::_M_temporaries</b>, and <b>std::partial_sum()</b>.</p>
<p>Referenced by <b>__parallel_random_shuffle_drs()</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>balanced_quicksort_tag</b> __parallelism) [inline]</h3>
<p>Choose balanced quicksort for parallel sorting.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, <b>__parallel_sort_qsb()</b>, and <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>default_parallel_tag</b> __parallelism) [inline]</h3>
<p>Choose multiway mergesort with exact splitting, for parallel sorting.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, and <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>multiway_mergesort_exact_tag</b> __parallelism) [inline]</h3>
<p>Choose multiway mergesort with exact splitting, for parallel sorting.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, <b>_GLIBCXX_CALL</b>, and <b>parallel_sort_mwms()</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>multiway_mergesort_sampling_tag</b> __parallelism) [inline]</h3>
<p>Choose multiway mergesort with splitting by sampling, for parallel sorting.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, <b>_GLIBCXX_CALL</b>, and <b>parallel_sort_mwms()</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>multiway_mergesort_tag</b> __parallelism) [inline]</h3>
<p>Choose multiway mergesort, splitting variant at run-time, for parallel sorting.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_Settings::get()</b>, and <b>parallel_sort_mwms()</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>parallel_tag</b> __parallelism) [inline]</h3>
<p>Choose a parallel sorting algorithm.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, <b>__parallel_sort_qs()</b>, <b>__parallel_sort_qsb()</b>, <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_Settings::get()</b>, and <b>parallel_sort_mwms()</b>.</p> <h3>template&lt;bool __stable, typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort (_RAIter __begin, _RAIter __end, _Compare __comp, <b>quicksort_tag</b> __parallelism) [inline]</h3>
<p>Choose quicksort for parallel sorting.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__comp</i> Comparator.</p>
<p><b>Template Parameters</b></p>
<p><i>__stable</i> Sort stable.</p>
<p>References <b>__gnu_parallel::parallel_tag::__get_num_threads()</b>, <b>__parallel_sort_qs()</b>, and <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort_qs (_RAIter __begin, _RAIter __end, _Compare __comp, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Unbalanced quicksort main call.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator input sequence, ignored.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__num_threads</i> Number of threads that are allowed to work on this part.</p>
<p>References <b>__parallel_sort_qs_conquer()</b>, and <b>_GLIBCXX_CALL</b>.</p>
<p>Referenced by <b>__parallel_sort()</b>, and <b>__parallel_sort()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort_qs_conquer (_RAIter __begin, _RAIter __end, _Compare __comp, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Unbalanced quicksort conquer step.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of subsequence.
<br/>
<i>__end</i> End iterator of subsequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__num_threads</i> Number of threads that are allowed to work on this part.</p>
<p>References <b>__parallel_sort_qs_conquer()</b>, <b>__parallel_sort_qs_divide()</b>, and <b>__gnu_parallel::_Settings::get()</b>.</p>
<p>Referenced by <b>__parallel_sort_qs()</b>, and <b>__parallel_sort_qs_conquer()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __gnu_parallel::__parallel_sort_qs_divide (_RAIter __begin, _RAIter __end, _Compare __comp, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __pivot_rank, typename <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __num_samples, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Unbalanced quicksort divide step.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of subsequence.
<br/>
<i>__end</i> End iterator of subsequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__pivot_rank</i> Desired __rank of the pivot.
<br/>
<i>__num_samples</i> Choose pivot from that many samples.
<br/>
<i>__num_threads</i> Number of threads that are allowed to work on this part.</p>
<p>References <b>__parallel_partition()</b>, and <b>std::min()</b>.</p>
<p>Referenced by <b>__parallel_sort_qs_conquer()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__parallel_sort_qsb (_RAIter __begin, _RAIter __end, _Compare __comp, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Top-level quicksort routine.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__num_threads</i> Number of threads that are allowed to work on this part.</p>
<p>References <b>__qsb_conquer()</b>, <b>__rd_log2()</b>, <b>_GLIBCXX_CALL</b>, and <b>std::make_pair()</b>.</p>
<p>Referenced by <b>__parallel_sort()</b>, and <b>__parallel_sort()</b>.</p> <h3>template&lt;typename _IIter, class _OutputIterator&gt; _OutputIterator __gnu_parallel::__parallel_unique_copy (_IIter __first, _IIter __last, _OutputIterator __result) [inline]</h3>
<p>Parallel std::unique_copy(), without explicit equality predicate.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Begin iterator of input sequence.
<br/>
<i>__last</i> End iterator of input sequence.
<br/>
<i>__result</i> Begin iterator of result __sequence.</p>
<p><b>Returns</b></p>
<p>End iterator of result __sequence.</p>
<p>References <b>__parallel_unique_copy()</b>.</p> <h3>template&lt;typename _IIter, class _OutputIterator, class _BinaryPredicate&gt; _OutputIterator __gnu_parallel::__parallel_unique_copy (_IIter __first, _IIter __last, _OutputIterator __result, _BinaryPredicate __binary_pred)</h3>
<p>Parallel std::unique_copy(), w/__o explicit equality predicate.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Begin iterator of input sequence.
<br/>
<i>__last</i> End iterator of input sequence.
<br/>
<i>__result</i> Begin iterator of result __sequence.
<br/>
<i>__binary_pred</i> Equality predicate.</p>
<p><b>Returns</b></p>
<p>End iterator of result __sequence.</p>
<p>References <b>__equally_split()</b>, and <b>_GLIBCXX_CALL</b>.</p>
<p>Referenced by <b>__parallel_unique_copy()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__qsb_conquer (<b>_QSBThreadLocal</b>&lt; _RAIter &gt; ** __tls, _RAIter __begin, _RAIter __end, _Compare __comp, <b>_ThreadIndex</b> __iam, <b>_ThreadIndex</b> __num_threads, bool __parent_wait)</h3>
<p>Quicksort conquer step.</p>
<p><b>Parameters</b></p>
<p><i>__tls</i> Array of thread-local storages.
<br/>
<i>__begin</i> Begin iterator of subsequence.
<br/>
<i>__end</i> End iterator of subsequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__iam</i> Number of the thread processing this function.
<br/>
<i>__num_threads</i> Number of threads that are allowed to work on this part.</p>
<p>References <b>__qsb_conquer()</b>, <b>__qsb_divide()</b>, <b>__qsb_local_sort_with_helping()</b>, <b>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;::_M_elements_leftover</b>, <b>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;::_M_initial</b>, <b>std::max()</b>, and <b>std::min()</b>.</p>
<p>Referenced by <b>__parallel_sort_qsb()</b>, and <b>__qsb_conquer()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; <b>std::iterator_traits</b>&lt; _RAIter &gt;::difference_type __gnu_parallel::__qsb_divide (_RAIter __begin, _RAIter __end, _Compare __comp, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Balanced quicksort divide step.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of subsequence.
<br/>
<i>__end</i> End iterator of subsequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__num_threads</i> Number of threads that are allowed to work on this part.</p>
<p><b>Precondition</b></p>
<p>(__end-__begin)&gt;=1</p>
<p>References <b>__median_of_three_iterators()</b>, and <b>__parallel_partition()</b>.</p>
<p>Referenced by <b>__qsb_conquer()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; void __gnu_parallel::__qsb_local_sort_with_helping (<b>_QSBThreadLocal</b>&lt; _RAIter &gt; ** __tls, _Compare &amp; __comp, <b>_ThreadIndex</b> __iam, bool __wait)</h3>
<p>Quicksort step doing load-balanced local sort.</p>
<p><b>Parameters</b></p>
<p><i>__tls</i> Array of thread-local storages.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__iam</i> Number of the thread processing this function.</p>
<p>References <b>__yield()</b>, <b>_GLIBCXX_PARALLEL_ASSERTIONS</b>, <b>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;::_M_elements_leftover</b>, <b>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;::_M_initial</b>, <b>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;::_M_leftover_parts</b>, <b>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;::_M_num_threads</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::make_pair()</b>, and <b>__gnu_parallel::_Settings::sort_qsb_base_case_maximal_n</b>.</p>
<p>Referenced by <b>__qsb_conquer()</b>.</p> <h3>template&lt;typename _RandomNumberGenerator&gt; int __gnu_parallel::__random_number_pow2 (int __logp, _RandomNumberGenerator &amp; __rng) [inline]</h3>
<p>Generate a random number in [0,2^__logp).</p>
<p><b>Parameters</b></p>
<p><i>__logp</i> Logarithm (basis 2) of the upper range __bound.
<br/>
<i>__rng</i> Random number generator to use.</p>
<p>Referenced by <b>__parallel_random_shuffle_drs_pu()</b>, and <b>__sequential_random_shuffle()</b>.</p> <h3>template&lt;typename _Size&gt; _Size __gnu_parallel::__rd_log2 (_Size __n) [inline]</h3>
<p>Calculates the rounded-down logarithm of __n for base 2.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Argument.</p>
<p><b>Returns</b></p>
<p>Returns 0 for any argument &lt;1.</p>
<p>Referenced by <b>__gnu_parallel::_LoserTreeBase&lt; _Tp, _Compare &gt;::_LoserTreeBase()</b>, <b>__parallel_random_shuffle_drs()</b>, <b>__parallel_sort_qsb()</b>, <b>__round_up_to_pow2()</b>, <b>__sequential_random_shuffle()</b>, <b>multiseq_partition()</b>, and <b>multiseq_selection()</b>.</p> <h3>template&lt;typename _Tp&gt; _Tp __gnu_parallel::__round_up_to_pow2 (_Tp __x)</h3>
<p>Round up to the next greater power of 2.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> _Integer to round up</p>
<p>References <b>__rd_log2()</b>.</p>
<p>Referenced by <b>__parallel_random_shuffle_drs()</b>, <b>__sequential_random_shuffle()</b>, and <b>multiseq_selection()</b>.</p> <h3>template&lt;typename __RAIter1, typename __RAIter2, typename _Pred&gt; __RAIter1 __gnu_parallel::__search_template (__RAIter1 __begin1, __RAIter1 __end1, __RAIter2 __begin2, __RAIter2 __end2, _Pred __pred)</h3>
<p>Parallel std::search.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__end2</i> End iterator of second sequence.
<br/>
<i>__pred</i> Find predicate.</p>
<p><b>Returns</b></p>
<p>Place of finding in first sequences.</p>
<p>References <b>__calc_borders()</b>, <b>__equally_split()</b>, <b>_GLIBCXX_CALL</b>, <b>std::max()</b>, and <b>std::min()</b>.</p> <h3>template&lt;bool __stable, bool __sentinels, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __gnu_parallel::__sequential_multiway_merge (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename <b>std::iterator_traits</b>&lt; typename <b>std::iterator_traits</b>&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp; __sentinel, _DifferenceTp __length, _Compare __comp)</h3>
<p>Sequential multi-way merging switch. The _GLIBCXX_PARALLEL_DECISION is based on the branching factor and runtime settings.</p>
<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, possibly larger than the number of elements available.
<br/>
<i>__sentinel</i> The sequences have __a __sentinel element.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>__is_sorted()</b>, <b>__merge_advance()</b>, <b>_GLIBCXX_CALL</b>, <b>_GLIBCXX_PARALLEL_LENGTH</b>, and <b>std::min()</b>.</p>
<p>Referenced by <b>multiway_merge()</b>, <b>multiway_merge_sentinels()</b>, and <b>parallel_multiway_merge()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; void __gnu_parallel::__sequential_random_shuffle (_RAIter __begin, _RAIter __end, _RandomNumberGenerator &amp; __rng)</h3>
<p>Sequential cache-efficient random shuffle.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__rng</i> Random number generator to use.</p>
<p>References <b>__random_number_pow2()</b>, <b>__rd_log2()</b>, <b>__round_up_to_pow2()</b>, <b>__sequential_random_shuffle()</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>__gnu_parallel::_Settings::L2_cache_size</b>, <b>std::max()</b>, <b>std::min()</b>, <b>std::partial_sum()</b>, and <b>__gnu_parallel::_Settings::TLB_size</b>.</p>
<p>Referenced by <b>__parallel_random_shuffle_drs()</b>, <b>__parallel_random_shuffle_drs_pu()</b>, and <b>__sequential_random_shuffle()</b>.</p> <h3>template&lt;typename _IIter&gt; void __gnu_parallel::__shrink (<b>std::vector</b>&lt; _IIter &gt; &amp; __os_starts, size_t &amp; __count_to_two, size_t &amp; __range_length)</h3>
<p>Combines two ranges into one and thus halves the number of ranges.</p>
<p><b>Parameters</b></p>
<p><i>__os_starts</i> Start positions worked on (oversampled).
<br/>
<i>__count_to_two</i> Counts up to 2.
<br/>
<i>__range_length</i> Current length of a chunk.</p>
<p>References <b>std::vector&lt; _Tp, _Alloc &gt;::size()</b>.</p>
<p>Referenced by <b>__shrink_and_double()</b>.</p> <h3>template&lt;typename _IIter&gt; void __gnu_parallel::__shrink_and_double (<b>std::vector</b>&lt; _IIter &gt; &amp; __os_starts, size_t &amp; __count_to_two, size_t &amp; __range_length, const bool __make_twice)</h3>
<p>Shrinks and doubles the ranges.</p>
<p><b>Parameters</b></p>
<p><i>__os_starts</i> Start positions worked on (oversampled).
<br/>
<i>__count_to_two</i> Counts up to 2.
<br/>
<i>__range_length</i> Current length of a chunk.
<br/>
<i>__make_twice</i> Whether the __os_starts is allowed to be grown or not</p>
<p>References <b>__shrink()</b>, <b>std::vector&lt; _Tp, _Alloc &gt;::resize()</b>, and <b>std::vector&lt; _Tp, _Alloc &gt;::size()</b>.</p>
<p>Referenced by <b>list_partition()</b>.</p> <h3>void __gnu_parallel::__yield () [inline]</h3>
<p>Yield control to another thread, without waiting for the end of the time slice.</p>
<p>Referenced by <b>__for_each_template_random_access_workstealing()</b>, and <b>__qsb_local_sort_with_helping()</b>.</p> <h3>template&lt;typename _IIter, typename _FunctorType&gt; size_t __gnu_parallel::list_partition (const _IIter __begin, const _IIter __end, _IIter * __starts, size_t * __lengths, const int __num_parts, _FunctorType &amp; __f, int __oversampling = 0)</h3>
<p>Splits a sequence given by input iterators into parts of almost equal size. The function needs only one pass over the sequence.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of input sequence.
<br/>
<i>__end</i> End iterator of input sequence.
<br/>
<i>__starts</i> Start iterators for the resulting parts, dimension __num_parts+1. For convenience, __starts [__num_parts] contains the end iterator of the sequence.
<br/>
<i>__lengths</i> Length of the resulting parts.
<br/>
<i>__num_parts</i> Number of parts to split the sequence into.
<br/>
<i>__f</i> Functor to be applied to each element by traversing __it
<br/>
<i>__oversampling</i> Oversampling factor. If 0, then the partitions will differ in at most $rt{thrm{end} - thrm{begin}}$ elements. Otherwise, the ratio between the longest and the shortest part is bounded by $1/(thrm{oversampling} dot thrm{num_parts})$</p>
<p><b>Returns</b></p>
<p>Length of the whole sequence.</p>
<p>References <b>__shrink_and_double()</b>, and <b>std::vector&lt; _Tp, _Alloc &gt;::size()</b>.</p> <h3>template&lt;typename _Tp&gt; const _Tp &amp; __gnu_parallel::max (const _Tp &amp; __a, const _Tp &amp; __b) [inline]</h3>
<p>Equivalent to std::max.</p>
<p>Referenced by <b>__for_each_template_random_access_workstealing()</b>.</p> <h3>template&lt;typename _Tp&gt; const _Tp &amp; __gnu_parallel::min (const _Tp &amp; __a, const _Tp &amp; __b) [inline]</h3>
<p>Equivalent to std::min.</p>
<p>Referenced by <b>__for_each_template_random_access_ed()</b>, <b>__for_each_template_random_access_omp_loop()</b>, and <b>__for_each_template_random_access_workstealing()</b>.</p> <h3>template&lt;typename _RanSeqs, typename _RankType, typename _RankIterator, typename _Compare&gt; void __gnu_parallel::multiseq_partition (_RanSeqs __begin_seqs, _RanSeqs __end_seqs, _RankType __rank, _RankIterator __begin_offsets, _Compare __comp = <b>std::less</b>&lt; typename <b>std::iterator_traits</b>&lt;typename <b>std::iterator_traits</b>&lt;_RanSeqs&gt;::value_type:: first_type&gt;::value_type&gt;()<b>)</b></h3>
<p>Splits several sorted sequences at a certain global __rank, resulting in a splitting point for each sequence. The sequences are passed via a sequence of random-access iterator pairs, none of the sequences may be empty. If there are several equal elements across the split, the ones on the __left side will be chosen from sequences with smaller number.</p>
<p><b>Parameters</b></p>
<p><i>__begin_seqs</i> Begin of the sequence of iterator pairs.
<br/>
<i>__end_seqs</i> End of the sequence of iterator pairs.
<br/>
<i>__rank</i> The global rank to partition at.
<br/>
<i>__begin_offsets</i> A random-access __sequence __begin where the __result will be stored in. Each element of the sequence is an iterator that points to the first element on the greater part of the respective __sequence.
<br/>
<i>__comp</i> The ordering functor, defaults to std::less&lt;_Tp&gt;.</p>
<p>References <b>__rd_log2()</b>, <b>_GLIBCXX_CALL</b>, <b>std::distance()</b>, <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::empty()</b>, <b>std::make_pair()</b>, <b>std::max()</b>, <b>std::min()</b>, <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::pop()</b>, <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::push()</b>, and <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::top()</b>.</p>
<p>Referenced by <b>multiway_merge_exact_splitting()</b>.</p> <h3>template&lt;typename _Tp, typename _RanSeqs, typename _RankType, typename _Compare&gt; _Tp __gnu_parallel::multiseq_selection (_RanSeqs __begin_seqs, _RanSeqs __end_seqs, _RankType __rank, _RankType &amp; __offset, _Compare __comp = <b>std::less</b>&lt;_Tp&gt;()<b>)</b></h3>
<p>Selects the element at a certain global __rank from several sorted sequences. The sequences are passed via a sequence of random-access iterator pairs, none of the sequences may be empty.</p>
<p><b>Parameters</b></p>
<p><i>__begin_seqs</i> Begin of the sequence of iterator pairs.
<br/>
<i>__end_seqs</i> End of the sequence of iterator pairs.
<br/>
<i>__rank</i> The global rank to partition at.
<br/>
<i>__offset</i> The rank of the selected element in the global subsequence of elements equal to the selected element. If the selected element is unique, this number is 0.
<br/>
<i>__comp</i> The ordering functor, defaults to std::less.</p>
<p>References <b>__rd_log2()</b>, <b>__round_up_to_pow2()</b>, <b>_GLIBCXX_CALL</b>, <b>std::distance()</b>, <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::empty()</b>, <b>std::make_pair()</b>, <b>std::max()</b>, <b>std::min()</b>, <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::pop()</b>, <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::push()</b>, and <b>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;::top()</b>.</p> <h3>template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut __gnu_parallel::multiway_merge (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, <b>__gnu_parallel::sequential_tag</b> )</h3>
<p>Multiway Merge Frontend. Merge the sequences specified by seqs_begin and __seqs_end into __target. __seqs_begin and __seqs_end must point to a sequence of pairs. These pairs must contain an iterator to the beginning of a sequence in their first entry and an iterator the _M_end of the same sequence in their second entry.</p>

<p>Ties are broken arbitrarily. See stable_multiway_merge for a variant that breaks ties by sequence number but is slower.</p>

<p>The first entries of the pairs (i.e. the begin iterators) will be moved forward.</p>

<p>The output sequence has to provide enough space for all elements that are written to it.</p>

<p>This function will merge the input sequences:</p>

<ul> <li>not stable</li> <li>parallel, depending on the input size and Settings</li> <li>using sampling for splitting</li> <li>not using sentinels</li>
</ul>
<p>Example:</p>

<pre>  int sequences[10][10];
  for (int __i = 0; __i &lt; 10; ++__i)
    for (int __j = 0; __i &lt; 10; ++__j)
      sequences[__i][__j] = __j;
  int __out[33];
  std::vector&lt;std::pair&lt;int*&gt; &gt; seqs;
  for (int __i = 0; __i &lt; 10; ++__i)
    { seqs.push(std::make_pair&lt;int*&gt;(sequences[__i],
                                     sequences[__i] + 10)) }
  multiway_merge(seqs.begin(), seqs.end(), __target, std::less&lt;int&gt;(), 33);</pre>
<p><b>See also</b></p>
<p>stable_multiway_merge</p>
<p><b>Precondition</b></p>
<p>All input sequences must be sorted.</p>
<p>Target must provide enough space to merge out length elements or the number of elements in all sequences, whichever is smaller.</p> <p><b>Postcondition</b></p>
<p>[__target, return __value) contains merged __elements from the input sequences.</p>
<p>return __value - __target = min(__length, number of elements in all <br/> sequences).</p> <p><b>Template Parameters</b></p>
<p><i>_RAIterPairIterator</i> iterator over sequence of pairs of iterators
<br/>
<i>_RAIterOut</i> iterator over target sequence
<br/>
<i>_DifferenceTp</i> difference type for the sequence
<br/>
<i>_Compare</i> strict weak ordering type to compare elements in sequences</p>
<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> __begin of sequence __sequence
<br/>
<i>__seqs_end</i> _M_end of sequence __sequence
<br/>
<i>__target</i> target sequence to merge to.
<br/>
<i>__comp</i> strict weak ordering to use for element comparison.
<br/>
<i>__length</i> Maximum length to merge, possibly larger than the number of elements available.</p>
<p><b>Returns</b></p>
<p>_M_end iterator of output sequence</p>
<p>References <b>__sequential_multiway_merge()</b>, and <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;template&lt; typename _RAI, typename _Cp &gt; class iterator, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __gnu_parallel::multiway_merge_3_variant (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)</h3>
<p>Highly efficient 3-way merging procedure. Merging is done with the algorithm implementation described by Peter Sanders. Basically, the idea is to minimize the number of necessary comparison after merging an element. The implementation trick that makes this fast is that the order of the sequences is stored in the instruction pointer (translated into labels in C++).</p>

<p>This works well for merging up to 4 sequences.</p>

<p>Note that making the merging stable does <i>not</i> come at a performance hit.</p>

<p>Whether the merging is done guarded or unguarded is selected by the used iterator class.</p>

<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, less equal than the total number of elements available.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;template&lt; typename _RAI, typename _Cp &gt; class iterator, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __gnu_parallel::multiway_merge_4_variant (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)</h3>
<p>Highly efficient 4-way merging procedure. Merging is done with the algorithm implementation described by Peter Sanders. Basically, the idea is to minimize the number of necessary comparison after merging an element. The implementation trick that makes this fast is that the order of the sequences is stored in the instruction pointer (translated into goto labels in C++).</p>

<p>This works well for merging up to 4 sequences.</p>

<p>Note that making the merging stable does <i>not</i> come at a performance hit.</p>

<p>Whether the merging is done guarded or unguarded is selected by the used iterator class.</p>

<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, less equal than the total number of elements available.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;bool __stable, typename _RAIterIterator, typename _Compare, typename _DifferenceType&gt; void __gnu_parallel::multiway_merge_exact_splitting (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _DifferenceType __length, _DifferenceType __total_length, _Compare __comp, <b>std::vector</b>&lt; <b>std::pair</b>&lt; _DifferenceType, _DifferenceType &gt; &gt; * __pieces)</h3>
<p>Exact splitting for parallel multiway-merge routine. None of the passed sequences may be empty.</p>
<p>References <b>__equally_split()</b>, <b>_GLIBCXX_PARALLEL_LENGTH</b>, <b>std::vector&lt; _Tp, _Alloc &gt;::begin()</b>, <b>std::vector&lt; _Tp, _Alloc &gt;::end()</b>, <b>multiseq_partition()</b>, and <b>std::vector&lt; _Tp, _Alloc &gt;::resize()</b>.</p>
<p>Referenced by <b>__parallel_merge_advance()</b>.</p> <h3>template&lt;typename _LT, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __gnu_parallel::multiway_merge_loser_tree (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)</h3>
<p>Multi-way merging procedure for a high branching factor, guarded case. This merging variant uses a LoserTree class as selected by _LT.</p>

<p>Stability is selected through the used LoserTree class _LT.</p>

<p>At least one non-empty sequence is required.</p>

<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, less equal than the total number of elements available.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>_GLIBCXX_CALL</b>, and <b>_GLIBCXX_PARALLEL_LENGTH</b>.</p> <h3>template&lt;typename _UnguardedLoserTree, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __gnu_parallel::multiway_merge_loser_tree_sentinel (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename <b>std::iterator_traits</b>&lt; typename <b>std::iterator_traits</b>&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp; __sentinel, _DifferenceTp __length, _Compare __comp)</h3>
<p>Multi-way merging procedure for a high branching factor, requiring sentinels to exist.</p>
<p><b>Template Parameters</b></p>
<p><i>_UnguardedLoserTree</i> Loser Tree variant to use for the unguarded merging.</p>
<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, less equal than the total number of elements available.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>__is_sorted()</b>, <b>_GLIBCXX_CALL</b>, and <b>multiway_merge_loser_tree_unguarded()</b>.</p> <h3>template&lt;typename _LT, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt; _RAIter3 __gnu_parallel::multiway_merge_loser_tree_unguarded (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename <b>std::iterator_traits</b>&lt; typename <b>std::iterator_traits</b>&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp; __sentinel, _DifferenceTp __length, _Compare __comp)</h3>
<p>Multi-way merging procedure for a high branching factor, unguarded case. Merging is done using the LoserTree class _LT.</p>

<p>Stability is selected by the used LoserTrees.</p>

<p><b>Precondition</b></p>
<p>No input will run out of elements during the merge.</p>
<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, less equal than the total number of elements available.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>_GLIBCXX_CALL</b>.</p>
<p>Referenced by <b>multiway_merge_loser_tree_sentinel()</b>.</p> <h3>template&lt;bool __stable, typename _RAIterIterator, typename _Compare, typename _DifferenceType&gt; void __gnu_parallel::multiway_merge_sampling_splitting (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _DifferenceType __length, _DifferenceType __total_length, _Compare __comp, <b>std::vector</b>&lt; <b>std::pair</b>&lt; _DifferenceType, _DifferenceType &gt; &gt; * __pieces)</h3>
<p>Sampling based splitting for parallel multiway-merge routine.</p>
<p>References <b>_GLIBCXX_PARALLEL_LENGTH</b>, <b>__gnu_parallel::_Settings::get()</b>, and <b>__gnu_parallel::_Settings::merge_oversampling</b>.</p> <h3>template&lt;typename _RAIterPairIterator, typename _RAIterOut, typename _DifferenceTp, typename _Compare&gt; _RAIterOut __gnu_parallel::multiway_merge_sentinels (_RAIterPairIterator __seqs_begin, _RAIterPairIterator __seqs_end, _RAIterOut __target, _DifferenceTp __length, _Compare __comp, <b>__gnu_parallel::sequential_tag</b> )</h3>
<p>Multiway Merge Frontend. Merge the sequences specified by seqs_begin and __seqs_end into __target. __seqs_begin and __seqs_end must point to a sequence of pairs. These pairs must contain an iterator to the beginning of a sequence in their first entry and an iterator the _M_end of the same sequence in their second entry.</p>

<p>Ties are broken arbitrarily. See stable_multiway_merge for a variant that breaks ties by sequence number but is slower.</p>

<p>The first entries of the pairs (i.e. the begin iterators) will be moved forward accordingly.</p>

<p>The output sequence has to provide enough space for all elements that are written to it.</p>

<p>This function will merge the input sequences:</p>

<ul> <li>not stable</li> <li>parallel, depending on the input size and Settings</li> <li>using sampling for splitting</li> <li>using sentinels</li>
</ul>
<p>You have to take care that the element the _M_end iterator points to is readable and contains a value that is greater than any other non-sentinel value in all sequences.</p>

<p>Example:</p>

<pre>  int sequences[10][11];
  for (int __i = 0; __i &lt; 10; ++__i)
    for (int __j = 0; __i &lt; 11; ++__j)
      sequences[__i][__j] = __j; // __last one is sentinel!
  int __out[33];
  std::vector&lt;std::pair&lt;int*&gt; &gt; seqs;
  for (int __i = 0; __i &lt; 10; ++__i)
    { seqs.push(std::make_pair&lt;int*&gt;(sequences[__i],
                                     sequences[__i] + 10)) }
  multiway_merge(seqs.begin(), seqs.end(), __target, std::less&lt;int&gt;(), 33);</pre>
<p><b>Precondition</b></p>
<p>All input sequences must be sorted.</p>
<p>Target must provide enough space to merge out length elements or the number of elements in all sequences, whichever is smaller.</p>

<p>For each __i, __seqs_begin[__i].second must be the end marker of the sequence, but also reference the one more __sentinel element.</p> <p><b>Postcondition</b></p>
<p>[__target, return __value) contains merged __elements from the input sequences.</p>
<p>return __value - __target = min(__length, number of elements in all <br/> sequences).</p> <p><b>See also</b></p>
<p>stable_multiway_merge_sentinels</p>
<p><b>Template Parameters</b></p>
<p><i>_RAIterPairIterator</i> iterator over sequence of pairs of iterators
<br/>
<i>_RAIterOut</i> iterator over target sequence
<br/>
<i>_DifferenceTp</i> difference type for the sequence
<br/>
<i>_Compare</i> strict weak ordering type to compare elements in sequences</p>
<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> __begin of sequence __sequence
<br/>
<i>__seqs_end</i> _M_end of sequence __sequence
<br/>
<i>__target</i> target sequence to merge to.
<br/>
<i>__comp</i> strict weak ordering to use for element comparison.
<br/>
<i>__length</i> Maximum length to merge, possibly larger than the number of elements available.</p>
<p><b>Returns</b></p>
<p>_M_end iterator of output sequence</p>
<p>References <b>__sequential_multiway_merge()</b>, and <b>_GLIBCXX_CALL</b>.</p> <h3>template&lt;bool __stable, bool __sentinels, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Splitter, typename _Compare&gt; _RAIter3 __gnu_parallel::parallel_multiway_merge (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _Splitter __splitter, _DifferenceTp __length, _Compare __comp, <b>_ThreadIndex</b> __num_threads)</h3>
<p>Parallel multi-way merge routine. The _GLIBCXX_PARALLEL_DECISION is based on the branching factor and runtime settings.</p>

<p>Must not be called if the number of sequences is 1.</p>

<p><b>Template Parameters</b></p>
<p><i>_Splitter</i> functor to split input (either __exact or sampling based)
<br/>
<i>__stable</i> Stable merging incurs a performance penalty.
<br/>
<i>__sentinel</i> Ignored.</p>
<p><b>Parameters</b></p>
<p><i>__seqs_begin</i> Begin iterator of iterator pair input sequence.
<br/>
<i>__seqs_end</i> End iterator of iterator pair input sequence.
<br/>
<i>__target</i> Begin iterator of output sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__length</i> Maximum length to merge, possibly larger than the number of elements available.</p>
<p><b>Returns</b></p>
<p>End iterator of output sequence.</p>
<p>References <b>__is_sorted()</b>, <b>__sequential_multiway_merge()</b>, <b>_GLIBCXX_CALL</b>, <b>_GLIBCXX_PARALLEL_LENGTH</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::make_pair()</b>, <b>__gnu_parallel::_Settings::merge_oversampling</b>, and <b>std::min()</b>.</p>
<p>Referenced by <b>__parallel_merge_advance()</b>.</p> <h3>template&lt;bool __stable, bool __exact, typename _RAIter, typename _Compare&gt; void __gnu_parallel::parallel_sort_mwms (_RAIter __begin, _RAIter __end, _Compare __comp, <b>_ThreadIndex</b> __num_threads)</h3>
<p>PMWMS main call.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__comp</i> Comparator.
<br/>
<i>__num_threads</i> Number of threads to use.</p>
<p>References <b>_GLIBCXX_CALL</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_num_threads</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_offsets</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_pieces</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_samples</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_source</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_starts</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_temporary</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>parallel_sort_mwms_pu()</b>, and <b>__gnu_parallel::_Settings::sort_mwms_oversampling</b>.</p>
<p>Referenced by <b>__parallel_sort()</b>, <b>__parallel_sort()</b>, <b>__parallel_sort()</b>, and <b>__parallel_sort()</b>.</p> <h3>template&lt;bool __stable, bool __exact, typename _RAIter, typename _Compare&gt; void __gnu_parallel::parallel_sort_mwms_pu (<b>_PMWMSSortingData</b>&lt; _RAIter &gt; * __sd, _Compare &amp; __comp)</h3>
<p>PMWMS code executed by each thread.</p>
<p><b>Parameters</b></p>
<p><i>__sd</i> Pointer to algorithm data.
<br/>
<i>__comp</i> Comparator.</p>
<p>References <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_num_threads</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_pieces</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_source</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_starts</b>, <b>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;::_M_temporary</b>, <b>__gnu_parallel::_Settings::get()</b>, <b>std::make_pair()</b>, <b>__gnu_parallel::_Settings::sort_mwms_oversampling</b>, and <b>std::uninitialized_copy()</b>.</p>
<p>Referenced by <b>parallel_sort_mwms()</b>.</p> <h2>Variable Documentation</h2> <h3>const int __gnu_parallel::_CASable_bits [static]</h3>
<p>Number of bits of _CASable.</p>
<p>Referenced by <b>__decode2()</b>, and <b>__encode2()</b>.</p> <h3>const <b>_CASable</b> __gnu_parallel::_CASable_mask [static]</h3>
<p>_CASable with the right half of bits set to 1.</p>
<p>Referenced by <b>__decode2()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>

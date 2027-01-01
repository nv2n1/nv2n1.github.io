---
title: "__gnu_parallel::_Settings(3)"
name: "__gnu_parallel-_settings"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_settings/"
description: "__gnu_parallel::_Settings – class _Settings Run-time settings for the parallel mode including all tunable parameters."
---

<p>__gnu_parallel::_Settings – class _Settings Run-time settings for the parallel mode including all tunable parameters.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;settings.h&gt;</code></pre><h3>Static Public Member Functions</h3><p>static const _Settings &amp; get () throw () Get the global settings. static void set (_Settings &amp;) throw () Set the global settings.</p><h3>Public Attributes</h3><p>_SequenceIndex accumulate_minimal_n Minimal input size for accumulate. unsigned int adjacent_difference_minimal_n Minimal input size for adjacent_difference. _AlgorithmStrategy algorithm_strategy unsigned int cache_line_size Overestimation of cache line size. Used to avoid false sharing, i.e. elements of different threads are at least this amount apart. _SequenceIndex count_minimal_n Minimal input size for count and count_if. _SequenceIndex fill_minimal_n Minimal input size for fill. _FindAlgorithm find_algorithm double find_increasing_factor Block size increase factor for find. _SequenceIndex find_initial_block_size Initial block size for find. _SequenceIndex find_maximum_block_size Maximal block size for find. float find_scale_factor Block size scale-down factor with respect to current position. _SequenceIndex find_sequential_search_size Start with looking for this many elements sequentially, for find. _SequenceIndex for_each_minimal_n Minimal input size for for_each. _SequenceIndex generate_minimal_n Minimal input size for generate. unsigned long long L1_cache_size size of the L1 cache in bytes (underestimation). unsigned long long L2_cache_size size of the L2 cache in bytes (underestimation). _SequenceIndex max_element_minimal_n Minimal input size for max_element. _SequenceIndex merge_minimal_n Minimal input size for merge. unsigned int merge_oversampling Oversampling factor for merge. _SplittingAlgorithm merge_splitting _SequenceIndex min_element_minimal_n Minimal input size for min_element. _MultiwayMergeAlgorithm multiway_merge_algorithm int multiway_merge_minimal_k Oversampling factor for multiway_merge. _SequenceIndex multiway_merge_minimal_n Minimal input size for multiway_merge. unsigned int multiway_merge_oversampling Oversampling factor for multiway_merge. _SplittingAlgorithm multiway_merge_splitting _SequenceIndex nth_element_minimal_n Minimal input size for nth_element. _SequenceIndex partial_sort_minimal_n Minimal input size for partial_sort. _PartialSumAlgorithm partial_sum_algorithm float partial_sum_dilation Ratio for partial_sum. Assume sumandwriteresult"tobethisfactorslowerthanjustsum. unsigned int partial_sum_minimal_n Minimal input size for partial_sum. double partition_chunk_share Chunk size for partition, relative to input size. If &gt; 0.0, this value overrides partition_chunk_size. _SequenceIndex partition_chunk_size Chunk size for partition. _SequenceIndex partition_minimal_n Minimal input size for partition. _SequenceIndex qsb_steals The number of stolen ranges in load-balanced quicksort. unsigned int random_shuffle_minimal_n Minimal input size for random_shuffle. _SequenceIndex replace_minimal_n Minimal input size for replace and replace_if. _SequenceIndex search_minimal_n Minimal input size for search and search_n. _SequenceIndex set_difference_minimal_n Minimal input size for set_difference. _SequenceIndex set_intersection_minimal_n Minimal input size for set_intersection. _SequenceIndex set_symmetric_difference_minimal_n Minimal input size for set_symmetric_difference. _SequenceIndex set_union_minimal_n Minimal input size for set_union. _SortAlgorithm sort_algorithm _SequenceIndex sort_minimal_n Minimal input size for parallel sorting. unsigned int sort_mwms_oversampling Oversampling factor for parallel std::sort (MWMS). unsigned int sort_qs_num_samples_preset Such many samples to take to find a good pivot (quicksort). _SequenceIndex sort_qsb_base_case_maximal_n Maximal subsequence __length to switch to unbalanced __base case. Applies to std::sort with dynamically load-balanced quicksort. _SplittingAlgorithm sort_splitting unsigned int TLB_size size of the Translation Lookaside Buffer (underestimation). _SequenceIndex transform_minimal_n Minimal input size for parallel std::transform. _SequenceIndex unique_copy_minimal_n Minimal input size for unique_copy. _SequenceIndex workstealing_chunk_size</p><h2>Detailed Description</h2>
<p>class _Settings Run-time settings for the parallel mode including all tunable parameters.</p> <h2>Member Function Documentation</h2> <h3>const _Settings &amp; __gnu_parallel::_Settings::get () [static]</h3>
<p>Get the global settings.</p>
<p>Referenced by <b>__gnu_parallel::__find_template()</b>, <b>__gnu_parallel::__find_template()</b>, <b>__gnu_parallel::__find_template()</b>, <b>__gnu_parallel::__for_each_template_random_access_workstealing()</b>, <b>__gnu_parallel::__parallel_nth_element()</b>, <b>__gnu_parallel::__parallel_partial_sum()</b>, <b>__gnu_parallel::__parallel_partial_sum_linear()</b>, <b>__gnu_parallel::__parallel_partition()</b>, <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort_qs_conquer()</b>, <b>__gnu_parallel::__qsb_local_sort_with_helping()</b>, <b>__gnu_parallel::__sequential_random_shuffle()</b>, <b>__gnu_parallel::multiway_merge_sampling_splitting()</b>, <b>__gnu_parallel::parallel_multiway_merge()</b>, <b>__gnu_parallel::parallel_sort_mwms()</b>, and <b>__gnu_parallel::parallel_sort_mwms_pu()</b>.</p> <h3>void __gnu_parallel::_Settings::set (_Settings &amp; ) [static]</h3>
<p>Set the global settings.</p>
<p>References <b>accumulate_minimal_n</b>, <b>adjacent_difference_minimal_n</b>, <b>cache_line_size</b>, <b>count_minimal_n</b>, <b>fill_minimal_n</b>, <b>find_increasing_factor</b>, <b>find_initial_block_size</b>, <b>find_maximum_block_size</b>, <b>find_scale_factor</b>, <b>find_sequential_search_size</b>, <b>for_each_minimal_n</b>, <b>generate_minimal_n</b>, <b>L1_cache_size</b>, <b>L2_cache_size</b>, <b>max_element_minimal_n</b>, <b>merge_minimal_n</b>, <b>merge_oversampling</b>, <b>min_element_minimal_n</b>, <b>multiway_merge_minimal_k</b>, <b>multiway_merge_minimal_n</b>, <b>multiway_merge_oversampling</b>, <b>nth_element_minimal_n</b>, <b>partial_sort_minimal_n</b>, <b>partial_sum_dilation</b>, <b>partial_sum_minimal_n</b>, <b>partition_chunk_share</b>, <b>partition_chunk_size</b>, <b>partition_minimal_n</b>, <b>qsb_steals</b>, <b>random_shuffle_minimal_n</b>, <b>replace_minimal_n</b>, <b>search_minimal_n</b>, <b>set()</b>, <b>set_difference_minimal_n</b>, <b>set_intersection_minimal_n</b>, <b>set_symmetric_difference_minimal_n</b>, <b>set_union_minimal_n</b>, <b>sort_minimal_n</b>, <b>sort_mwms_oversampling</b>, <b>sort_qs_num_samples_preset</b>, <b>sort_qsb_base_case_maximal_n</b>, <b>TLB_size</b>, <b>transform_minimal_n</b>, and <b>unique_copy_minimal_n</b>.</p>
<p>Referenced by <b>set()</b>.</p> <h2>Member Data Documentation</h2> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::accumulate_minimal_n</h3>
<p>Minimal input size for accumulate.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::adjacent_difference_minimal_n</h3>
<p>Minimal input size for adjacent_difference.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::cache_line_size</h3>
<p>Overestimation of cache line size. Used to avoid false sharing, i.e. elements of different threads are at least this amount apart.</p>
<p>Referenced by <b>__gnu_parallel::__for_each_template_random_access_workstealing()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::count_minimal_n</h3>
<p>Minimal input size for count and count_if.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::fill_minimal_n</h3>
<p>Minimal input size for fill.</p>
<p>Referenced by <b>set()</b>.</p> <h3>double __gnu_parallel::_Settings::find_increasing_factor</h3>
<p>Block size increase factor for find.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::find_initial_block_size</h3>
<p>Initial block size for find.</p>
<p>Referenced by <b>__gnu_parallel::__find_template()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::find_maximum_block_size</h3>
<p>Maximal block size for find.</p>
<p>Referenced by <b>set()</b>.</p> <h3>float __gnu_parallel::_Settings::find_scale_factor</h3>
<p>Block size scale-down factor with respect to current position.</p>
<p>Referenced by <b>__gnu_parallel::__find_template()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::find_sequential_search_size</h3>
<p>Start with looking for this many elements sequentially, for find.</p>
<p>Referenced by <b>__gnu_parallel::__find_template()</b>, <b>__gnu_parallel::__find_template()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::for_each_minimal_n</h3>
<p>Minimal input size for for_each.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::generate_minimal_n</h3>
<p>Minimal input size for generate.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned long long __gnu_parallel::_Settings::L1_cache_size</h3>
<p>size of the L1 cache in bytes (underestimation).</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned long long __gnu_parallel::_Settings::L2_cache_size</h3>
<p>size of the L2 cache in bytes (underestimation).</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, <b>__gnu_parallel::__sequential_random_shuffle()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::max_element_minimal_n</h3>
<p>Minimal input size for max_element.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::merge_minimal_n</h3>
<p>Minimal input size for merge.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::merge_oversampling</h3>
<p>Oversampling factor for merge.</p>
<p>Referenced by <b>__gnu_parallel::multiway_merge_sampling_splitting()</b>, <b>__gnu_parallel::parallel_multiway_merge()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::min_element_minimal_n</h3>
<p>Minimal input size for min_element.</p>
<p>Referenced by <b>set()</b>.</p> <h3>int __gnu_parallel::_Settings::multiway_merge_minimal_k</h3>
<p>Oversampling factor for multiway_merge.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::multiway_merge_minimal_n</h3>
<p>Minimal input size for multiway_merge.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::multiway_merge_oversampling</h3>
<p>Oversampling factor for multiway_merge.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::nth_element_minimal_n</h3>
<p>Minimal input size for nth_element.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_nth_element()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::partial_sort_minimal_n</h3>
<p>Minimal input size for partial_sort.</p>
<p>Referenced by <b>set()</b>.</p> <h3>float __gnu_parallel::_Settings::partial_sum_dilation</h3>
<p>Ratio for partial_sum. Assume &quot;sum and write result&quot; to be this factor slower than just &quot;sum&quot;.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_partial_sum_linear()</b>, and <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::partial_sum_minimal_n</h3>
<p>Minimal input size for partial_sum.</p>
<p>Referenced by <b>set()</b>.</p> <h3>double __gnu_parallel::_Settings::partition_chunk_share</h3>
<p>Chunk size for partition, relative to input size. If &gt; 0.0, this value overrides partition_chunk_size.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_partition()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::partition_chunk_size</h3>
<p>Chunk size for partition.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_partition()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::partition_minimal_n</h3>
<p>Minimal input size for partition.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_nth_element()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::qsb_steals</h3>
<p>The number of stolen ranges in load-balanced quicksort.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::random_shuffle_minimal_n</h3>
<p>Minimal input size for random_shuffle.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::replace_minimal_n</h3>
<p>Minimal input size for replace and replace_if.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::search_minimal_n</h3>
<p>Minimal input size for search and search_n.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::set_difference_minimal_n</h3>
<p>Minimal input size for set_difference.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::set_intersection_minimal_n</h3>
<p>Minimal input size for set_intersection.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::set_symmetric_difference_minimal_n</h3>
<p>Minimal input size for set_symmetric_difference.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::set_union_minimal_n</h3>
<p>Minimal input size for set_union.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::sort_minimal_n</h3>
<p>Minimal input size for parallel sorting.</p>
<p>Referenced by <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::sort_mwms_oversampling</h3>
<p>Oversampling factor for parallel std::sort (MWMS).</p>
<p>Referenced by <b>__gnu_parallel::parallel_sort_mwms()</b>, <b>__gnu_parallel::parallel_sort_mwms_pu()</b>, and <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::sort_qs_num_samples_preset</h3>
<p>Such many samples to take to find a good pivot (quicksort).</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::sort_qsb_base_case_maximal_n</h3>
<p>Maximal subsequence __length to switch to unbalanced __base case. Applies to std::sort with dynamically load-balanced quicksort.</p>
<p>Referenced by <b>__gnu_parallel::__qsb_local_sort_with_helping()</b>, and <b>set()</b>.</p> <h3>unsigned int __gnu_parallel::_Settings::TLB_size</h3>
<p>size of the Translation Lookaside Buffer (underestimation).</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, <b>__gnu_parallel::__sequential_random_shuffle()</b>, and <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::transform_minimal_n</h3>
<p>Minimal input size for parallel std::transform.</p>
<p>Referenced by <b>set()</b>.</p> <h3><b>_SequenceIndex</b> __gnu_parallel::_Settings::unique_copy_minimal_n</h3>
<p>Minimal input size for unique_copy.</p>
<p>Referenced by <b>set()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>

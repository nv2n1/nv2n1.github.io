---

title: "hwloc_bitmap_taskset_snprintf(3)"
name: "hwloc_bitmap_taskset_snprintf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_bitmap_taskset_snprintf/"
description: "hwlocality_bitmap – The bitmap API"
---

<p>hwlocality_bitmap – The bitmap API</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define hwloc_bitmap_foreach_begin(id, bitmap)
#define hwloc_bitmap_foreach_end()</code></pre><h3>Typedefs</h3><pre><code>typedef struct hwloc_bitmap_s * hwloc_bitmap_t
typedef const struct hwloc_bitmap_s * hwloc_const_bitmap_t</code></pre><h3>Functions</h3><pre><code>hwloc_bitmap_t hwloc_bitmap_alloc (void)
hwloc_bitmap_t hwloc_bitmap_alloc_full (void)
void hwloc_bitmap_free (hwloc_bitmap_t bitmap)
hwloc_bitmap_t hwloc_bitmap_dup (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_copy (hwloc_bitmap_t dst, hwloc_const_bitmap_t src)
int hwloc_bitmap_snprintf (char *restrict buf, size_t buflen, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_asprintf (char **strp, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_sscanf (hwloc_bitmap_t bitmap, const char *restrict string)
int hwloc_bitmap_list_snprintf (char *restrict buf, size_t buflen, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_list_asprintf (char **strp, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_list_sscanf (hwloc_bitmap_t bitmap, const char *restrict string)
int hwloc_bitmap_taskset_snprintf (char *restrict buf, size_t buflen, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_taskset_asprintf (char **strp, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_taskset_sscanf (hwloc_bitmap_t bitmap, const char *restrict string)
void hwloc_bitmap_zero (hwloc_bitmap_t bitmap)
void hwloc_bitmap_fill (hwloc_bitmap_t bitmap)
int hwloc_bitmap_only (hwloc_bitmap_t bitmap, unsigned id)
int hwloc_bitmap_allbut (hwloc_bitmap_t bitmap, unsigned id)
int hwloc_bitmap_from_ulong (hwloc_bitmap_t bitmap, unsigned long mask)
int hwloc_bitmap_from_ith_ulong (hwloc_bitmap_t bitmap, unsigned i, unsigned long mask)
int hwloc_bitmap_from_ulongs (hwloc_bitmap_t bitmap, unsigned nr, const unsigned long *masks)
int hwloc_bitmap_set (hwloc_bitmap_t bitmap, unsigned id)
int hwloc_bitmap_set_range (hwloc_bitmap_t bitmap, unsigned begin, int end)
int hwloc_bitmap_set_ith_ulong (hwloc_bitmap_t bitmap, unsigned i, unsigned long mask)
int hwloc_bitmap_clr (hwloc_bitmap_t bitmap, unsigned id)
int hwloc_bitmap_clr_range (hwloc_bitmap_t bitmap, unsigned begin, int end)
int hwloc_bitmap_singlify (hwloc_bitmap_t bitmap)
unsigned long hwloc_bitmap_to_ulong (hwloc_const_bitmap_t bitmap)
unsigned long hwloc_bitmap_to_ith_ulong (hwloc_const_bitmap_t bitmap, unsigned i)
int hwloc_bitmap_to_ulongs (hwloc_const_bitmap_t bitmap, unsigned nr, unsigned long *masks)
int hwloc_bitmap_nr_ulongs (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_isset (hwloc_const_bitmap_t bitmap, unsigned id)
int hwloc_bitmap_iszero (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_isfull (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_first (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_next (hwloc_const_bitmap_t bitmap, int prev)
int hwloc_bitmap_last (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_weight (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_first_unset (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_next_unset (hwloc_const_bitmap_t bitmap, int prev)
int hwloc_bitmap_last_unset (hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_or (hwloc_bitmap_t res, hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_and (hwloc_bitmap_t res, hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_andnot (hwloc_bitmap_t res, hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_xor (hwloc_bitmap_t res, hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_not (hwloc_bitmap_t res, hwloc_const_bitmap_t bitmap)
int hwloc_bitmap_intersects (hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_isincluded (hwloc_const_bitmap_t sub_bitmap, hwloc_const_bitmap_t super_bitmap)
int hwloc_bitmap_isequal (hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_compare_first (hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)
int hwloc_bitmap_compare (hwloc_const_bitmap_t bitmap1, hwloc_const_bitmap_t bitmap2)</code></pre><h2>Detailed Description</h2>
<p>The <b>hwloc_bitmap_t</b> type represents a set of integers (positive or null). A bitmap may be of infinite size (all bits are set after some point). A bitmap may even be full if all bits are set.</p>

<p>Bitmaps are used by hwloc for sets of OS processors (which may actually be hardware threads) as by <b>hwloc_cpuset_t</b> (a typedef for <b>hwloc_bitmap_t</b>), or sets of NUMA memory nodes as <b>hwloc_nodeset_t</b> (also a typedef for <b>hwloc_bitmap_t</b>). Those are used for cpuset and nodeset fields in the <b>hwloc_obj</b> structure, see <b>Object Sets (hwloc_cpuset_t and hwloc_nodeset_t)</b>.</p>

<p><i>Both CPU and node sets are always indexed by OS physical number.</i> However users should usually not build CPU and node sets manually (e.g. with <b>hwloc_bitmap_set()</b>). One should rather use existing object sets and combine them with <b>hwloc_bitmap_or()</b>, etc. For instance, binding the current thread on a pair of cores may be performed with:</p>

<pre>hwloc_obj_t core1 = ... , core2 = ... ;
hwloc_bitmap_t set = hwloc_bitmap_alloc();
hwloc_bitmap_or(set, core1-&gt;cpuset, core2-&gt;cpuset);
hwloc_set_cpubind(topology, set, HWLOC_CPUBIND_THREAD);
hwloc_bitmap_free(set);
</pre>
<p><b>Note</b></p>
<p>Most functions below return 0 on success and -1 on error. The usual error case would be an internal failure to realloc/extend the storage of the bitmap (errno would be set to ENOMEM). See also <b>Error reporting in the API</b>.</p>
<p>Several examples of using the bitmap API are available under the doc/examples/ directory in the source tree. Regression tests such as tests/hwloc/hwloc_bitmap*.c also make intensive use of this API.</p> <h2>Macro Definition Documentation</h2> <h3>#define hwloc_bitmap_foreach_begin( id, bitmap)</h3>
<p>Loop macro iterating on bitmap bitmap. The loop must start with <b>hwloc_bitmap_foreach_begin()</b> and end with <b>hwloc_bitmap_foreach_end()</b> followed by a terminating ';'.</p>

<p>id is the loop variable; it should be an unsigned int. The first iteration will set id to the lowest index in the bitmap. Successive iterations will iterate through, in order, all remaining indexes set in the bitmap. To be specific: each iteration will return a value for id such that hwloc_bitmap_isset(bitmap, id) is true.</p>

<p>The assert prevents the loop from being infinite if the bitmap is infinitely set.</p> <h3>#define hwloc_bitmap_foreach_end()</h3>
<p>End of loop macro iterating on a bitmap. Needs a terminating ';'.</p>

<p><b>See also</b></p>
<p><b>hwloc_bitmap_foreach_begin()</b></p> <h2>Typedef Documentation</h2> <h3>typedef struct hwloc_bitmap_s* <b>hwloc_bitmap_t</b></h3>
<p>Set of bits represented as an opaque pointer to an internal bitmap.</p> <h3>typedef const struct hwloc_bitmap_s* <b>hwloc_const_bitmap_t</b></h3>
<p>a non-modifiable <b>hwloc_bitmap_t</b></p> <h2>Function Documentation</h2> <h3>int hwloc_bitmap_allbut (<b>hwloc_bitmap_t</b> bitmap, unsigned id)</h3>
<p>Fill the bitmap and clear the index id.</p> <h3><b>hwloc_bitmap_t</b> hwloc_bitmap_alloc (void )</h3>
<p>Allocate a new empty bitmap.</p>
<p><b>Returns</b></p>
<p>A valid bitmap or NULL.</p>
<p>The bitmap should be freed by a corresponding call to <b>hwloc_bitmap_free()</b>.</p> <h3><b>hwloc_bitmap_t</b> hwloc_bitmap_alloc_full (void )</h3>
<p>Allocate a new full bitmap.</p>
<p><b>Returns</b></p>
<p>A valid bitmap or NULL.</p>
<p>The bitmap should be freed by a corresponding call to <b>hwloc_bitmap_free()</b>.</p> <h3>int hwloc_bitmap_and (<b>hwloc_bitmap_t</b> res, <b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>And bitmaps bitmap1 and bitmap2 and store the result in bitmap res. res can be the same as bitmap1 or bitmap2</p> <h3>int hwloc_bitmap_andnot (<b>hwloc_bitmap_t</b> res, <b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>And bitmap bitmap1 and the negation of bitmap2 and store the result in bitmap res. res can be the same as bitmap1 or bitmap2</p> <h3>int hwloc_bitmap_asprintf (char ** strp, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Stringify a bitmap into a newly allocated string in the default hwloc format. Print the bits set inside a bitmap as a comma-separated list of hexadecimal 32-bit blocks. A bitmap containing bits 1, 33, 34, and all from 64 to 95 is printed as &quot;0xffffffff,0x00000006,0x00000002&quot;.</p>

<p><b>Returns</b></p>
<p>the number of characters that were written (not including the ending \0).</p>
<p>-1 on error, for instance with errno set to ENOMEM on failure to allocate the output string.</p> <p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, it contains physical indexes.</b> This should be clearly indicated when displaying such bitmaps to end users. See also <b>How do I convert between logical and OS/physical indexes?</b></p> <h3>int hwloc_bitmap_clr (<b>hwloc_bitmap_t</b> bitmap, unsigned id)</h3>
<p>Remove index id from bitmap bitmap.</p> <h3>int hwloc_bitmap_clr_range (<b>hwloc_bitmap_t</b> bitmap, unsigned begin, int end)</h3>
<p>Remove indexes from begin to end in bitmap bitmap. If end is -1, the range is infinite.</p> <h3>int hwloc_bitmap_compare (<b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>Compare bitmaps bitmap1 and bitmap2 in lexicographic order. Lexicographic comparison of bitmaps, starting for their highest indexes. Compare last indexes first, then second, etc. The empty bitmap is considered lower than anything.</p>

<p><b>Returns</b></p>
<p>-1 if bitmap1 is considered smaller than bitmap2.</p>
<p>1 if bitmap1 is considered larger than bitmap2.</p>

<p>0 if bitmaps are equal (contrary to <b>hwloc_bitmap_compare_first()</b>).</p> <p>For instance comparing binary bitmaps 0011 and 0110 returns -1 (hence 0011 is considered smaller than 0110). Comparing 00101 and 01010 returns -1 too.</p>

<p><b>Note</b></p>
<p>This is different from the non-existing hwloc_bitmap_compare_last() which would only compare the highest index of each bitmap.</p> <h3>int hwloc_bitmap_compare_first (<b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>Compare bitmaps bitmap1 and bitmap2 using their lowest index. A bitmap is considered smaller if its least significant bit is smaller. The empty bitmap is considered higher than anything (because its least significant bit does not exist).</p>

<p><b>Returns</b></p>
<p>-1 if bitmap1 is considered smaller than bitmap2.</p>
<p>1 if bitmap1 is considered larger than bitmap2.</p> <p>For instance comparing binary bitmaps 0011 and 0110 returns -1 (hence 0011 is considered smaller than 0110) because least significant bit of 0011 (0001) is smaller than least significant bit of 0110 (0010). Comparing 01001 and 00110 would also return -1 for the same reason.</p>

<p><b>Returns</b></p>
<p>0 if bitmaps are considered equal, even if they are not strictly equal. They just need to have the same least significant bit. For instance, comparing binary bitmaps 0010 and 0110 returns 0 because they have the same least significant bit.</p> <h3>int hwloc_bitmap_copy (<b>hwloc_bitmap_t</b> dst, <b>hwloc_const_bitmap_t</b> src)</h3>
<p>Copy the contents of bitmap src into the already allocated bitmap dst.</p> <h3><b>hwloc_bitmap_t</b> hwloc_bitmap_dup (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Duplicate bitmap bitmap by allocating a new bitmap and copying bitmap contents. If bitmap is NULL, NULL is returned.</p> <h3>void hwloc_bitmap_fill (<b>hwloc_bitmap_t</b> bitmap)</h3>
<p>Fill bitmap bitmap with all possible indexes (even if those objects don't exist or are otherwise unavailable).</p> <h3>int hwloc_bitmap_first (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Compute the first index (least significant bit) in bitmap bitmap.</p>
<p><b>Returns</b></p>
<p>the first index set in bitmap.</p>
<p>-1 if bitmap is empty.</p> <h3>int hwloc_bitmap_first_unset (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Compute the first unset index (least significant bit) in bitmap bitmap.</p>
<p><b>Returns</b></p>
<p>the first unset index in bitmap.</p>
<p>-1 if bitmap is full.</p> <h3>void hwloc_bitmap_free (<b>hwloc_bitmap_t</b> bitmap)</h3>
<p>Free bitmap bitmap. If bitmap is NULL, no operation is performed.</p> <h3>int hwloc_bitmap_from_ith_ulong (<b>hwloc_bitmap_t</b> bitmap, unsigned i, unsigned long mask)</h3>
<p>Setup bitmap bitmap from unsigned long mask used as i -th subset.</p> <h3>int hwloc_bitmap_from_ulong (<b>hwloc_bitmap_t</b> bitmap, unsigned long mask)</h3>
<p>Setup bitmap bitmap from unsigned long mask.</p> <h3>int hwloc_bitmap_from_ulongs (<b>hwloc_bitmap_t</b> bitmap, unsigned nr, const unsigned long * masks)</h3>
<p>Setup bitmap bitmap from unsigned longs masks used as first nr subsets.</p> <h3>int hwloc_bitmap_intersects (<b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>Test whether bitmaps bitmap1 and bitmap2 intersects.</p>
<p><b>Returns</b></p>
<p>1 if bitmaps intersect, 0 otherwise.</p>
<p><b>Note</b></p>
<p>The empty bitmap does not intersect any other bitmap.</p> <h3>int hwloc_bitmap_isequal (<b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>Test whether bitmap bitmap1 is equal to bitmap bitmap2.</p>
<p><b>Returns</b></p>
<p>1 if bitmaps are equal, 0 otherwise.</p> <h3>int hwloc_bitmap_isfull (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Test whether bitmap bitmap is completely full.</p>
<p><b>Returns</b></p>
<p>1 if bitmap is full, 0 otherwise.</p>
<p><b>Note</b></p>
<p>A full bitmap is always infinitely set.</p> <h3>int hwloc_bitmap_isincluded (<b>hwloc_const_bitmap_t</b> sub_bitmap, <b>hwloc_const_bitmap_t</b> super_bitmap)</h3>
<p>Test whether bitmap sub_bitmap is part of bitmap super_bitmap.</p>
<p><b>Returns</b></p>
<p>1 if sub_bitmap is included in super_bitmap, 0 otherwise.</p>
<p><b>Note</b></p>
<p>The empty bitmap is considered included in any other bitmap.</p> <h3>int hwloc_bitmap_isset (<b>hwloc_const_bitmap_t</b> bitmap, unsigned id)</h3>
<p>Test whether index id is part of bitmap bitmap.</p>
<p><b>Returns</b></p>
<p>1 if the bit at index id is set in bitmap bitmap, 0 otherwise.</p> <h3>int hwloc_bitmap_iszero (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Test whether bitmap bitmap is empty.</p>
<p><b>Returns</b></p>
<p>1 if bitmap is empty, 0 otherwise.</p> <h3>int hwloc_bitmap_last (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Compute the last index (most significant bit) in bitmap bitmap.</p>
<p><b>Returns</b></p>
<p>the last index set in bitmap.</p>
<p>-1 if bitmap is empty, or if bitmap is infinitely set.</p> <h3>int hwloc_bitmap_last_unset (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Compute the last unset index (most significant bit) in bitmap bitmap.</p>
<p><b>Returns</b></p>
<p>the last index unset in bitmap.</p>
<p>-1 if bitmap is full, or if bitmap is not infinitely set.</p> <h3>int hwloc_bitmap_list_asprintf (char ** strp, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Stringify a bitmap into a newly allocated list string. Lists are comma-separated indexes or ranges. Ranges are dash separated indexes. A bitmap containing bits 1, 33, 34, and all from 64 to 95 is printed as &quot;1,33-34,64-95&quot;. The last range may not have an ending index if the bitmap is infinitely set.</p>

<p><b>Returns</b></p>
<p>the number of characters that were written (not including the ending \0).</p>
<p>-1 on error, for instance with errno set to ENOMEM on failure to allocate the output string.</p> <p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, it contains physical indexes.</b> This should be clearly indicated when displaying such bitmaps to end users. See also <b>How do I convert between logical and OS/physical indexes?</b></p> <h3>int hwloc_bitmap_list_snprintf (char *restrict buf, size_t buflen, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Stringify a bitmap in the list format. Lists are comma-separated indexes or ranges. Ranges are dash separated indexes. A bitmap containing bits 1, 33, 34, and all from 64 to 95 is printed as &quot;1,33-34,64-95&quot;. The last range may not have an ending index if the bitmap is infinitely set.</p>

<p>Up to buflen characters may be written in buffer buf.</p>

<p>If buflen is 0, buf may safely be NULL.</p>

<p><b>Returns</b></p>
<p>the number of characters that were actually written if not truncating, or that would have been written (not including the ending \0).</p>
<p>-1 on error.</p> <p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, it contains physical indexes.</b> This should be clearly indicated when displaying such bitmaps to end users. See also <b>How do I convert between logical and OS/physical indexes?</b></p> <h3>int hwloc_bitmap_list_sscanf (<b>hwloc_bitmap_t</b> bitmap, const char *restrict string)</h3>
<p>Parse a list string and stores it in bitmap bitmap. Lists are comma-separated indexes or ranges. Ranges are dash separated indexes. String &quot;1,33-34,64-95&quot; is parsed as a bitmap containing bits 1, 33, 34, and all from 64 to 95. The last range may not have an ending index if the bitmap is infinitely set.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, the input string must contain physical indexes.</b></p> <h3>int hwloc_bitmap_next (<b>hwloc_const_bitmap_t</b> bitmap, int prev)</h3>
<p>Compute the next index in bitmap bitmap which is after index prev.</p>
<p><b>Returns</b></p>
<p>the first index set in bitmap if prev is -1.</p>
<p>the next index set in bitmap if prev is not -1.</p>

<p>-1 if no index with higher index is set in bitmap.</p> <h3>int hwloc_bitmap_next_unset (<b>hwloc_const_bitmap_t</b> bitmap, int prev)</h3>
<p>Compute the next unset index in bitmap bitmap which is after index prev.</p>
<p><b>Returns</b></p>
<p>the first index unset in bitmap if prev is -1.</p>
<p>the next index unset in bitmap if prev is not -1.</p>

<p>-1 if no index with higher index is unset in bitmap.</p> <h3>int hwloc_bitmap_not (<b>hwloc_bitmap_t</b> res, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Negate bitmap bitmap and store the result in bitmap res. res can be the same as bitmap</p> <h3>int hwloc_bitmap_nr_ulongs (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Return the number of unsigned longs required for storing bitmap bitmap entirely. This is the number of contiguous unsigned longs from the very first bit of the bitmap (even if unset) up to the last set bit. This is useful for knowing the nr parameter to pass to <b>hwloc_bitmap_to_ulongs()</b> (or which calls to <b>hwloc_bitmap_to_ith_ulong()</b> are needed) to entirely convert a bitmap into multiple unsigned longs.</p>

<p>When called on the output of <b>hwloc_topology_get_topology_cpuset()</b>, the returned number is large enough for all cpusets of the topology.</p>

<p><b>Returns</b></p>
<p>the number of unsigned longs required.</p>
<p>-1 if bitmap is infinite.</p> <h3>int hwloc_bitmap_only (<b>hwloc_bitmap_t</b> bitmap, unsigned id)</h3>
<p>Empty the bitmap bitmap and add bit id.</p> <h3>int hwloc_bitmap_or (<b>hwloc_bitmap_t</b> res, <b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>Or bitmaps bitmap1 and bitmap2 and store the result in bitmap res. res can be the same as bitmap1 or bitmap2</p> <h3>int hwloc_bitmap_set (<b>hwloc_bitmap_t</b> bitmap, unsigned id)</h3>
<p>Add index id in bitmap bitmap.</p> <h3>int hwloc_bitmap_set_ith_ulong (<b>hwloc_bitmap_t</b> bitmap, unsigned i, unsigned long mask)</h3>
<p>Replace i -th subset of bitmap bitmap with unsigned long mask.</p> <h3>int hwloc_bitmap_set_range (<b>hwloc_bitmap_t</b> bitmap, unsigned begin, int end)</h3>
<p>Add indexes from begin to end in bitmap bitmap. If end is -1, the range is infinite.</p> <h3>int hwloc_bitmap_singlify (<b>hwloc_bitmap_t</b> bitmap)</h3>
<p>Keep a single index among those set in bitmap bitmap. May be useful before binding so that the process does not have a chance of migrating between multiple processors in the original mask. Instead of running the task on any PU inside the given CPU set, the operating system scheduler will be forced to run it on a single of these PUs. It avoids a migration overhead and cache-line ping-pongs between PUs.</p>

<p><b>Note</b></p>
<p>This function is NOT meant to distribute multiple processes within a single CPU set. It always return the same single bit when called multiple times on the same input set. <b>hwloc_distrib()</b> may be used for generating CPU sets to distribute multiple tasks below a single multi-PU object.</p>
<p>This function cannot be applied to an object set directly. It should be applied to a copy (which may be obtained with <b>hwloc_bitmap_dup()</b>).</p> <h3>int hwloc_bitmap_snprintf (char *restrict buf, size_t buflen, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Stringify a bitmap in the default hwloc format. Print the bits set inside a bitmap as a comma-separated list of hexadecimal 32-bit blocks. A bitmap containing bits 1, 33, 34, and all from 64 to 95 is printed as &quot;0xffffffff,0x00000006,0x00000002&quot;.</p>

<p>Up to buflen characters may be written in buffer buf.</p>

<p>If buflen is 0, buf may safely be NULL.</p>

<p><b>Returns</b></p>
<p>the number of characters that were actually written if not truncating, or that would have been written (not including the ending \0).</p>
<p>-1 on error.</p> <p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, it contains physical indexes.</b> This should be clearly indicated when displaying such bitmaps to end users. See also <b>How do I convert between logical and OS/physical indexes?</b></p> <h3>int hwloc_bitmap_sscanf (<b>hwloc_bitmap_t</b> bitmap, const char *restrict string)</h3>
<p>Parse a bitmap string as the default hwloc format and stores it in bitmap bitmap. The input string should be a comma-separared list of hexadecimal 32-bit blocks. String &quot;0xffffffff,0x6,0x2&quot; is parsed as a bitmap containing all bits between 64 and 95, and bits 33, 34 and 1.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, the input string must contain physical indexes.</b></p> <h3>int hwloc_bitmap_taskset_asprintf (char ** strp, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Stringify a bitmap into a newly allocated taskset-specific string. The taskset program manipulates bitmap strings that contain a single (possible very long) hexadecimal number starting with 0x. A bitmap containing bits 1, 33, 34, and all from 64 to 95 is printed as &quot;0xffffffff0000000600000002&quot;.</p>

<p><b>Returns</b></p>
<p>the number of characters that were written (not including the ending \0).</p>
<p>-1 on error, for instance with errno set to ENOMEM on failure to allocate the output string.</p> <p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, it contains physical indexes.</b> This should be clearly indicated when displaying such bitmaps to end users. See also <b>How do I convert between logical and OS/physical indexes?</b></p> <h3>int hwloc_bitmap_taskset_snprintf (char *restrict buf, size_t buflen, <b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Stringify a bitmap in the taskset-specific format. The taskset program manipulates bitmap strings that contain a single (possible very long) hexadecimal number starting with 0x. A bitmap containing bits 1, 33, 34, and all from 64 to 95 is printed as &quot;0xffffffff0000000600000002&quot;.</p>

<p>Up to buflen characters may be written in buffer buf.</p>

<p>If buflen is 0, buf may safely be NULL.</p>

<p><b>Returns</b></p>
<p>the number of characters that were actually written if not truncating, or that would have been written (not including the ending \0).</p>
<p>-1 on error.</p> <p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, it contains physical indexes.</b> This should be clearly indicated when displaying such bitmaps to end users. See also <b>How do I convert between logical and OS/physical indexes?</b></p> <h3>int hwloc_bitmap_taskset_sscanf (<b>hwloc_bitmap_t</b> bitmap, const char *restrict string)</h3>
<p>Parse a taskset-specific bitmap string and stores it in bitmap bitmap. The taskset program manipulates bitmap strings that contain a single (possible very long) hexadecimal number starting with 0x. String &quot;0xffffffff0000000600000002&quot; is parsed as a bitmap containing all bits between 64 and 95, and bits 33, 34 and 1.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p><b>If the bitmap is a CPU or nodeset, the input string must contain physical indexes.</b></p> <h3>unsigned long hwloc_bitmap_to_ith_ulong (<b>hwloc_const_bitmap_t</b> bitmap, unsigned i)</h3>
<p>Convert the i -th subset of bitmap bitmap into unsigned long mask.</p> <h3>unsigned long hwloc_bitmap_to_ulong (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Convert the beginning part of bitmap bitmap into unsigned long mask.</p> <h3>int hwloc_bitmap_to_ulongs (<b>hwloc_const_bitmap_t</b> bitmap, unsigned nr, unsigned long * masks)</h3>
<p>Convert the first nr subsets of bitmap bitmap into the array of nr unsigned long masks. nr may be determined earlier with <b>hwloc_bitmap_nr_ulongs()</b>.</p>

<p><b>Returns</b></p>
<p>0</p> <h3>int hwloc_bitmap_weight (<b>hwloc_const_bitmap_t</b> bitmap)</h3>
<p>Compute the &quot;weight&quot; of bitmap bitmap (i.e., number of indexes that are in the bitmap).</p>
<p><b>Returns</b></p>
<p>the number of indexes that are in the bitmap.</p>
<p>-1 if bitmap is infinitely set.</p> <h3>int hwloc_bitmap_xor (<b>hwloc_bitmap_t</b> res, <b>hwloc_const_bitmap_t</b> bitmap1, <b>hwloc_const_bitmap_t</b> bitmap2)</h3>
<p>Xor bitmaps bitmap1 and bitmap2 and store the result in bitmap res. res can be the same as bitmap1 or bitmap2</p> <h3>void hwloc_bitmap_zero (<b>hwloc_bitmap_t</b> bitmap)</h3>
<p>Empty the bitmap bitmap.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>

---
title: "sg_vector_compute_diff(3)"
name: "sg_vector_compute_diff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_vector_compute_diff/"
description: "sg_vector_create, sg_vector_clear, sg_vector_resize, sg_vector_free, sg_vector_clone, sg_vector_clone_into, sg_vector_compute_diff, sg_prove_vector, sg_get_nelements, sg_free_stats_buf – statgrab vector management"
---

<p>sg_vector_create, sg_vector_clear, sg_vector_resize, sg_vector_free, sg_vector_clone, sg_vector_clone_into, sg_vector_compute_diff, sg_prove_vector, sg_get_nelements, sg_free_stats_buf – statgrab vector management</p> <h2>SYNOPSIS</h2>
<pre><code>#include "statgrab.h"
#include "vector.h"
struct sg_vector *sg_vector_create
(size_t block_size, size_t alloc_count, size_t initial_used, const sg_vector_init_info * const info);
void sg_vector_clear
(struct sg_vector *vector);
struct sg_vector *sg_vector_resize
(struct sg_vector *vector);
void sg_vector_free
(struct sg_vector *vector);
struct sg_vector *sg_vector_clone
(const struct sg_vector *src);
sg_error sg_vector_clone_into
(struct sg_vector **dest, const struct sg_vector *src);
sg_error sg_vector_compute_diff
(struct sg_vector **dest, const struct sg_vector *cur_vector, const struct sg_vector *last_vector);
sg_error sg_prove_vector
(const struct sg_vector *vec);
size_t sg_get_nelements
(const void *data);
sg_error sg_free_stats_buf
(void *data);</code></pre><h2>DESCRIPTION</h2>
<p><b>sg_vector_create</b>() allocates and initialises a new statgrab vector with initial_used elements ready for use. Space for alloc_count elements is initially allocated (to avoid too many calls to <b>realloc</b>() during later <b>sg_vector_resize</b>() calls). The value of block_size must be a power of 2, it's rounded up to the next power of 2 when it's not. If alloc_count is not a multiple of block_size, it's rounded up to the next multiple of block_size. It returns a pointer to the newly created vector.</p>
<p><b>sg_vector_clear</b>() destroys all elements contained in the given vector. In opposite to <b>sg_vector_resize</b>( x, 0 ) the allocated size of the vector remains untouched.</p>
<p><b>sg_vector_resize</b>() increases or decreases the amount of allocated elements in the specified vector. The amount of allocated elements is always a multiple of the initialisation parameter block_size. In the special case, <b>sg_vector_resize</b>() is called with 0 in argument new_count, the vector is freed after all vector elements had been destroyed. It returns the pointer to the resized vector.</p>
<p><b>sg_vector_free</b>() destroys all vector elements and deallocates the storage belonging to the given vector.</p>
<p><b>sg_vector_clone</b>() clones all elements of the given vector into a new vector created with the same specification as the referenced one. It returns a pointer to the cloned vector.</p>
<p><b>sg_vector_clone_into</b>() clones all elements of the given source vector into the given target vector. The target vector must be created for the same element data type as the source vector. It returns an error code != to SG_ERROR_NONE if something went wrong.</p>
<p><b>sg_vector_compute_diff</b>() computes a difference vector between the vector containing current statistics and another vector containing older statistics. If an element exists in the current vector but not in the opposite one, it's cloned into the result vector. If an element exists only in the opposite vector, it doesn't appear in the target vector. <b>sg_vector_compute_diff</b>() returns an error code != to SG_ERROR_NONE if something went wrong.</p>
<p><b>sg_prove_vector</b>() proves whether a pointer to a vector really points to a vector. In case the given vector pointer points to corrupted data, the program is aborted. When <b>sg_prove_vector</b>() returns, it returns SG_ERROR_NONE.</p>
<p><b>sg_get_nelements</b>() returns the number of elements the given data area, encompasses by a statgrab vector, contains. The vector head is internally calculated from the given pointer to the first vector element.</p>
<p><b>sg_free_stats_buf</b>() frees the vector emcompassing the given data area.</p> <h2>NOTES</h2>
<p>Except <b>sg_get_nelements</b>() and <b>sg_free_stats_buf</b>() none of above functions can be called from outside of the libstatgrab sources. The documented structures and APIs may change without warning. The description of all other API is intended to be read from libstatgrab developers only.</p>
<p>Each vector is created from two elements: the vector information and the list of elements:</p>

<pre>template &lt;class T, class Impl&gt;
struct sg_vector {
        size_t used_count;
        size_t alloc_count;
        size_t block_shift;
        Impl vector_implementation;
        T elements[alloc_count];
};
      </pre>
<p>Of course, it is not valid C, so being tricky was the solution:</p>

<pre>typedef struct sg_vector {
	size_t used_count;
	size_t alloc_count;
	size_t block_shift;
	struct sg_vector_init_info info;
} sg_vector;
struct sg_vector_size_helper {
	struct sg_vector v;
	long long ll;
};
#define VECTOR_SIZE offsetof(struct sg_vector_size_helper,ll)
/* Return the data ptr of a vector */
#define VECTOR_DATA(vector) \
	(vector ? (void *)(((char *)vector)+VECTOR_SIZE) : NULL)
#define VECTOR_ADDR_ARITH(ptr) \
	(sg_vector *)(((char *)(ptr))-VECTOR_SIZE)
/* Return the vector for a data */
#define VECTOR_ADDRESS(ptr) \
	((ptr) ? (SG_ERROR_NONE == sg_prove_vector(VECTOR_ADDR_ARITH(ptr)) ? VECTOR_ADDR_ARITH(ptr) : NULL ) : NULL)
      </pre>
<p>This also allows user functions as <b>sg_get_nelements</b>() and <b>sg_free_stats_buf</b>() to switch easily between the vector structure and the content.</p> <h3>THE VECTOR SPECIALISATION STRUCTURE</h3>
<p>As mentioned, the vector implementation uses strategies from the object oriented programming concept named &quot;polymorphism&quot;. A vector is described by a small object containing inherent attributes like element size and a bunch of &quot;virtual methods&quot; to do element related tasks like initialising or destroying elements.</p>

<pre>typedef void (*vector_init_function)(void *item);
typedef sg_error (*vector_copy_function)(const void *src, void *dst);
typedef sg_error (*vector_compute_diff_function)(void *dst, const void *src);
typedef int (*vector_compare_function)(const void *a, const void *b);
typedef void (*vector_destroy_function)(void *item);
struct sg_vector_init_info {
        size_t item_size;
        vector_init_function init_fn;
        vector_copy_function copy_fn;
        vector_compute_diff_function compute_diff_fn;
        vector_compare_function compare_fn;
        vector_destroy_function destroy_fn;
};
      </pre>
<p>The instances of struct sg_vector_init_info are conceptional statically initialised by using either the preprocessor macro <b>VECTOR_INIT_INFO_FULL_INIT</b>(type) or <b>VECTOR_INIT_INFO_EMPTY_INIT</b>(type). Here're some examples to demonstrate how it's meant:</p>
<p><b>Initialising CPU statistics vector description</b></p>

<pre>VECTOR_INIT_INFO_EMPTY_INIT(sg_cpu_stats);
          </pre>
<p><b>Initialising Host-Info statistics vector description</b></p>

<pre>static void sg_os_stats_item_init(sg_os_stats *d);
static void sg_os_stats_item_destroy(sg_os_stats *d);
#define sg_os_stats_item_copy NULL
#define sg_os_stats_item_compute_diff NULL
#define sg_os_stats_item_compare NULL
VECTOR_INIT_INFO_FULL_INIT(sg_os_stats);
          </pre>
<p><b>Initialising Disk-IO statistics vector description</b></p>

<pre>static void sg_disk_io_stats_item_init(sg_disk_io_stats *d);
static sg_error sg_disk_io_stats_item_copy(sg_disk_io_stats *d, const sg_disk_io_stats *s);
static sg_error sg_disk_io_stats_item_compute_diff(const sg_disk_io_stats *s, sg_disk_io_stats *d);
static int sg_disk_io_stats_item_compare(const sg_disk_io_stats *a, const sg_disk_io_stats *b);
static void sg_disk_io_stats_item_destroy(sg_disk_io_stats *d);
VECTOR_INIT_INFO_FULL_INIT(sg_disk_io_stats);
          </pre> <h3>WORKING WITH VECTORS</h3>
<p>To simplify the working with the vector management functions, some preprocessor macros are available. They are shown here as if they were functions to ease understanding.</p>
<p> <br/> struct sg_vector *<b>VECTOR_CREATE</b> <br/> (identifier <i>type</i>, size_t <i>block_size</i>); <br/>
</p>
<p> <br/> void <b>VECTOR_CLEAR</b> <br/> (struct sg_vector *<i>vector</i>); <br/>
</p>
<p> <br/> struct sg_vector *<b>VECTOR_CREATE_OR_RESIZE</b> <br/> (struct sg_vector *<i>vector</i>, size_t <i>new_count</i>, identifier <i>type</i>); <br/>
</p>
<p> <br/> void <b>VECTOR_UPDATE</b> <br/> (struct sg_vector **<i>vectorptr</i>, size_t <i>new_count</i>, datatype *<i>data</i>, identifier <i>datatype</i>); <br/>
</p>
<p> <br/> void <b>VECTOR_ITEM_COUNT</b> <br/> (struct sg_vector *<i>vector</i>); <br/>
</p>
<p><b>VECTOR_CREATE</b>() calls <b>sg_vector_create</b>() with alloc_count = block_size and initial_used = 0 using the vector specialisation type##_vector_init_info.</p>
<p><b>VECTOR_CLEAR</b>() simply calls <b>sg_vector_clear</b>(). This macro exists only for conformity.</p>
<p><b>VECTOR_CREATE_OR_RESIZE</b>() calls <b>sg_vector_create</b>() when the given vector pointer points to NULL or <b>sg_vector_resize</b>() otherwise. The result of the appropriate function is returned.</p>
<p><b>VECTOR_UPDATE</b>() calls <b>VECTOR_CREATE_OR_RESIZE</b>() and sets data to the first element of the resulting vector when a non-NULL pointer got, to NULL otherwise. When <b>VECTOR_CREATE_OR_RESIZE</b>() returns a NULL pointer and new_count is not equal to 0 (zero), the instructions from the macro <b>VECTOR_UPDATE_ERROR_CLEANUP</b> are executed to cleanup before returning from current subroutine with the error which has been occurred.</p>
<p><b>VECTOR_ITEM_COUNT</b>() returns 0 for a non-existing vector (vector == 0) and the number of containing elements otherwise.</p> <h2>RETURN VALUES</h2>
<p>Beside error codes, the return values, if any, are always a pointer to vector structures (struct sg_vector *).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>

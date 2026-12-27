---
title: "SDL_bsearch_r(3)"
name: "sdl_bsearch_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bsearch_r/"
description: "SDL_bsearch_r – Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function."
---

<p>SDL_bsearch_r – Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_bsearch_r(const void *key, const void *base, size_t nmemb, size_t size, SDL_CompareCallback_r compare, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>For example:</p>

<dl> 
 
<dd> <pre>typedef enum {
    sort_increasing,
    sort_decreasing,
} sort_method;
typedef struct {
    int key;
    const char *string;
} data;
int SDLCALL compare(const void *userdata, const void *a, const void *b)
{
    sort_method method = (sort_method)(uintptr_t)userdata;
    const data *A = (const data *)a;
    const data *B = (const data *)b;
    if (A-&gt;key &lt; B-&gt;key) {
        return (method == sort_increasing) ? -1 : 1;
    } else if (B-&gt;key &lt; A-&gt;key) {
        return (method == sort_increasing) ? 1 : -1;
    } else {
        return 0;
    }
}
data values[] = {
    { 1, &quot;first&quot; }, { 2, &quot;second&quot; }, { 3, &quot;third&quot; }
};
data key = { 2, NULL };
data *result = SDL_bsearch_r(&amp;key, values, SDL_arraysize(values), sizeof(values[0]), compare, (const void *)(uintptr_t)sort_increasing);
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>key</i></dt> 
<dd>a pointer to a key equal to the element being searched for.</dd> 
<dt><i>base</i></dt> 
<dd>a pointer to the start of the array.</dd> 
<dt><i>nmemb</i></dt> 
<dd>the number of elements in the array.</dd> 
<dt><i>size</i></dt> 
<dd>the size of the elements in the array.</dd> 
<dt><i>compare</i></dt> 
<dd>a function used to compare elements in the array.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer to pass to the compare function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the matching element in the array, or NULL if not found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_bsearch</b>(3), <b>SDL_qsort_r</b>(3)</p>

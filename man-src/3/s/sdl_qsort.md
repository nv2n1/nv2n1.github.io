---
title: "SDL_qsort(3)"
name: "sdl_qsort"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_qsort/"
description: "SDL_qsort – Sort an array."
---

<p>SDL_qsort – Sort an array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void SDL_qsort(void *base, size_t nmemb, size_t size, SDL_CompareCallback compare);</code></pre><h2>DESCRIPTION</h2>
<p>For example:</p>

<dl> 
 
<dd> <pre>typedef struct {
    int key;
    const char *string;
} data;
int SDLCALL compare(const void *a, const void *b)
{
    const data *A = (const data *)a;
    const data *B = (const data *)b;
    if (A-&gt;n &lt; B-&gt;n) {
        return -1;
    } else if (B-&gt;n &lt; A-&gt;n) {
        return 1;
    } else {
        return 0;
    }
}
data values[] = {
    { 3, &quot;third&quot; }, { 1, &quot;first&quot; }, { 2, &quot;second&quot; }
};
SDL_qsort(values, SDL_arraysize(values), sizeof(values[0]), compare);
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>base</i></dt> 
<dd>a pointer to the start of the array.</dd> 
<dt><i>nmemb</i></dt> 
<dd>the number of elements in the array.</dd> 
<dt><i>size</i></dt> 
<dd>the size of the elements in the array.</dd> 
<dt><i>compare</i></dt> 
<dd>a function used to compare elements in the array.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_bsearch</b>(3), <b>SDL_qsort_r</b>(3)</p>

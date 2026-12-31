---
title: "results(3)"
name: "results"
section: "3"
letter: "r"
url: "/docs/linux/man/3-results/"
description: "insertinit, insertsort, get_results, set_results, save_median, save_minimum – the lmbench results subsystem"
---

<p>insertinit, insertsort, get_results, set_results, save_median, save_minimum 	- the lmbench results subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include ``lmbench.h''
#define TRIES 11
typedef struct { uint64 u, n } value_t;
typedef struct { int N; value_t v[TRIES]; } result_t;
int sizeof_result(int N)
void insertinit(result_t *r)
void insertsort(uint64 u, uint64 n, result_t *r)
result_t* get_results()
void set_results(result_t *r)
void save_median()
void save_minimum()</code></pre><h2>DESCRIPTION</h2>
<p>These routines provide some simple data management functionality. In most cases, you will not need these routines.</p>
<p>The current timing results can be accessed using the routines in timing(3). The current timing results may be modified using <b>save_median</b> and <b>save_minimum</b>.</p>
<dl> 
<dt><b>int		sizeof_result(int N)</b></dt> 
<dd>returns the number of bytes to allocate for a result_t which contains <i>N</i> results.</dd> 
<dt><b>void	insertinit(result_t *r)</b></dt> 
<dd>initializes the results array.</dd> 
<dt><b>void	insertsort(uint64 u, uint64 n, result_t *r)</b></dt> 
<dd>insert <i>u</i> and <i>n</i> into <i>r</i>. Results are sorted in decreasing order by <i>u/n</i>.</dd> 
<dt><b>void	get_results(result_t *r)</b></dt> 
<dd>get a copy of the current results.</dd> 
<dt><b>void	set_results(result_t *r)</b></dt> 
<dd>save a copy <i>r</i> as the current results.</dd> 
<dt><b>void	save_median()</b></dt> 
<dd>sets the timing results to the median of the current results.</dd> 
<dt><b>void	save_minimum()</b></dt> 
<dd>sets the timing restuls to the minimum of the current results.</dd>
</dl>
<p>Results are sorted in ascending order, so the minimum value is at <b>TRIES-1</b> and the maximum value is at <b>0</b>.</p> <h2>FUTURES</h2>
<p>Development of <i>lmbench</i> is continuing.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lmbench(3), reporting(3), <a href="/docs/linux/man/3-results/">results</a>(3)</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>

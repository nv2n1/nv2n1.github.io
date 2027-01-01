---
title: "lmbench(3)"
name: "lmbench"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lmbench/"
description: "lmbench – benchmarking toolbox"
---

<p>lmbench – benchmarking toolbox</p> <h2>SYNOPSIS</h2>
<pre><code>#include ``lmbench.h''
typedef u_long iter_t
typedef (*benchmp_f)(iter_t iterations, void* cookie)
void benchmp(benchmp_f initialize, benchmp_f benchmark, benchmp_f cleanup, int enough, int parallel, int warmup, int repetitions, void* cookie)
uint64 get_n()
void milli(char *s, uint64 n)
void micro(char *s, uint64 n)
void nano(char *s, uint64 n)
void mb(uint64 bytes)
void kb(uint64 bytes)</code></pre><h2>DESCRIPTION</h2>
<p>Creating benchmarks using the <i>lmbench</i> timing harness is easy. Since it is so easy to measure performance using <i>lmbench ,</i> it is possible to quickly answer questions that arise during system design, development, or tuning. For example, image processing</p>
<p>There are two attributes that are critical for performance, latency and bandwidth, and <i>lmbench´s</i> timing harness makes it easy to measure and report results for both. Latency is usually important for frequently executed operations, and bandwidth is usually important when moving large chunks of data.</p>
<p>There are a number of factors to consider when building benchmarks.</p>
<p>The timing harness requires that the benchmarked operation be idempotent so that it can be repeated indefinitely.</p>
<p>The timing subsystem, <b>benchmp</b>, is passed up to three function pointers. Some benchmarks may need as few as one function pointer (for <i>benchmark</i>).</p>
<dl> 
<dt><b>void	benchmp(initialize, benchmark, cleanup, enough, parallel, warmup, repetitions, cookie)</b></dt> 
<dd>measures the performance of <i>benchmark</i> repeatedly and reports the median result. <i>benchmp</i> creates <i>parallel</i> sub-processes which run <i>benchmark</i> in parallel. This allows lmbench to measure the system's ability to scale as the number of client processes increases. Each sub-process executes <i>initialize</i> before starting the benchmarking cycle with <i>iterations</i> set to 0. It will call <i>initialize ,</i> <i>benchmark ,</i> and <i>cleanup</i> with <i>iterations</i> set to the number of iterations in the timing loop several times in order to collect <i>repetitions</i> results. The calls to <i>benchmark</i> are surrounded by <i>start</i> and <i>stop</i> call to time the amount of time it takes to do the benchmarked operation <i>iterations</i> times. After all the benchmark results have been collected, <i>cleanup</i> is called with <i>iterations set to 0 to cleanup any resources which</i> may have been allocated by <i>initialize</i> or <i>benchmark</i>. <i>cookie</i> is a void pointer to a hunk of memory that can be used to store any parameters or state that is needed by the benchmark.</dd> 
<dt><b>void	benchmp_getstate()</b></dt> 
<dd>returns a void pointer to the lmbench-internal state used during benchmarking. The state is not to be used or accessed directly by clients, but rather would be passed into <i>benchmp_interval.</i></dd> 
<dt><b>iter_t	benchmp_interval(void* state)</b></dt> 
<dd>returns the number of times the benchmark should execute its benchmark loop during this timing interval. This is used only for weird benchmarks which cannot implement the benchmark body in a function which can return, such as the page fault handler. Please see <i>lat_sig.c</i> for sample usage.</dd> 
<dt><b>uint64	get_n()</b></dt> 
<dd>returns the number of times <i>loop_body</i> was executed during the timing interval.</dd> 
<dt><b>void	milli(char *s, uint64 n)</b></dt> 
<dd>print out the time per operation in milli-seconds. <i>n</i> is the number of operations during the timing interval, which is passed as a parameter because each <i>loop_body</i> can contain several operations.</dd> 
<dt><b>void	micro(char *s, uint64 n)</b></dt> 
<dd>print the time per opertaion in micro-seconds.</dd> 
<dt><b>void	nano(char *s, uint64 n)</b></dt> 
<dd>print the time per operation in nano-seconds.</dd> 
<dt><b>void	mb(uint64 bytes)</b></dt> 
<dd>print the bandwidth in megabytes per second.</dd> 
<dt><b>void	kb(uint64 bytes)</b></dt> 
<dd>print the bandwidth in kilobytes per second.</dd>
</dl> <h2>USING lmbench</h2>
<p>Here is an example of a simple benchmark that measures the latency of the random number generator <b>lrand48()</b>:</p>
<dl> 
 
<dd><b>#include ``lmbench.h''</b> <p><b>void</b> <br/> <b>benchmark_lrand48(iter_t iterations, void* cookie)</b> <b>{</b> <br/> <b>	while(iterations-- &gt; 0)</b> <br/> <b>		lrand48();</b> <br/> <b>}</b></p> <p><b>int</b> <br/> <b>main(int argc, char *argv[])</b> <br/> <b>{</b> <br/> <b>	benchmp(NULL, benchmark_lrand48, NULL, 0, 1, 0, TRIES, NULL);</b> <br/> <b>	micro( lrand48()&quot;, get_n());&quot;</b> <br/> <b>	exit(0);</b> <br/> <b>}</b></p>  </dd>
</dl>
<p>Here is a simple benchmark that measures and reports the bandwidth of <b>bcopy</b>:</p>
<dl> 
 
<dd><b>#include ``lmbench.h''</b> <p><b>#define MB (1024 * 1024)</b> <br/> <b>#define SIZE (8 * MB)</b></p> <p><b>struct _state {</b> <br/> <b>	int size;</b> <br/> <b>	char* a;</b> <br/> <b>	char* b;</b> <br/> <b>};</b></p> <p><b>void</b> <br/> <b>initialize_bcopy(iter_t iterations, void* cookie)</b> <b>{</b> <br/> <b>	struct _state* state = (struct _state*)cookie;</b></p> <p><b> if (!iterations) return;</b> <br/> <b>	state-&gt;a = malloc(state-&gt;size);</b> <br/> <b>	state-&gt;b = malloc(state-&gt;size);</b> <br/> <b>	if (state-&gt;a == NULL || state-&gt;b == NULL)</b> <br/> <b>		<a href="/docs/linux/man/1-exit/">exit</a>(1);</b> <br/> <b>}</b></p> <p><b>void</b> <br/> <b>benchmark_bcopy(iter_t iterations, void* cookie)</b> <b>{</b> <br/> <b>	struct _state* state = (struct _state*)cookie;</b></p> <p><b>	while(iterations-- &gt; 0)</b> <br/> <b>		bcopy(state-&gt;a, state-&gt;b, state-&gt;size);</b> <br/> <b>}</b></p> <p><b>void</b> <br/> <b>cleanup_bcopy(iter_t iterations, void* cookie)</b> <b>{</b> <br/> <b>	struct _state* state = (struct _state*)cookie;</b></p> <p><b> if (!iterations) return;</b> <br/> <b>	free(state-&gt;a);</b> <br/> <b>	free(state-&gt;b);</b> <br/> <b>}</b></p> <p><b>int</b> <br/> <b>main(int argc, char *argv[])</b> <br/> <b>{</b> <br/> <b>	struct _state state;</b></p> <p><b>	state.size = SIZE;</b> <br/> <b>	benchmp(initialize_bcopy, benchmark_bcopy, cleanup_bcopy,</b> <br/> <b>		0, 1, 0, TRIES, &amp;state);</b> <br/> <b>	mb(get_n() * state.size);</b> <br/> <b>	exit(0);</b> <br/> <b>}</b></p>  </dd>
</dl>
<p>A slightly more complex version of the <b>bcopy</b> benchmark might measure bandwidth as a function of memory size and parallelism. The main procedure in this case might look something like this:</p>
<dl> 
 
<dd><b>int</b> <br/> <b>main(int argc, char *argv[])</b> <br/> <b>{</b> <br/> <b>	int	size, par;</b> <br/> <b>	struct _state state;</b> <p><b>	for (size = 64; size &lt;= SIZE; size &lt;&lt;= 1) {</b> <br/> <b>		for (par = 1; par &lt; 32; par &lt;&lt;= 1) {</b> <br/> <b>			state.size = size;</b> <br/> <b>			benchmp(initialize_bcopy, benchmark_bcopy,</b> <br/> <b>				cleanup_bcopy, 0, par, 0, TRIES, &amp;state);</b> <br/> <b>			fprintf(stderr, d%d</b> <br/> <b>			mb(par * get_n() * state.size);</b> <br/> <b>		}</b> <br/> <b>	}</b> <br/> <b>	exit(0);</b> <br/> <b>}</b></p>  </dd>
</dl> <h2>VARIABLES</h2>
<p>There are three environment variables that can be used to modify the <i>lmbench</i> timing subsystem: ENOUGH, TIMING_O, and LOOP_O.</p> <h2>FUTURES</h2>
<p>Development of <i>lmbench</i> is continuing.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), timing(3), reporting(3), <a href="/docs/linux/man/3-results/">results</a>(3).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>

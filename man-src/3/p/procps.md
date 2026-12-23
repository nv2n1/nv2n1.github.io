---
title: "procps(3)"
name: "procps"
section: "3"
letter: "p"
url: "/docs/linux/man/3-procps/"
description: "procps – API to access system level information in the /proc filesystem"
---

<p>procps – API to access system level information in the /proc filesystem</p> <h2>SYNOPSIS</h2>
<p>Five distinct interfaces are represented in this synopsis and named after the files they access in the /proc pseudo filesystem: diskstats, meminfo, slabinfo, stat and vmstat.</p><pre><code>#include &lt;libproc2/named_interface.h&gt;
int procps_new   (struct info **info);
int procps_ref   (struct info  *info);
int procps_unref (struct info **info);
struct result *procps_get (
    struct info *info,
[   const char *name,      ]   diskstats api only
    enum item item);
struct stack *procps_select (
    struct info *info,
[   const char *name,      ]   diskstats api only
    enum item *items,
    int numitems);
struct reaped *procps_reap (
    struct info *info,
[   enum reap_type what,   ]   stat api only
    enum item *items,
    int numitems);
struct stack **procps_sort (
    struct info *info,
    struct stack *stacks[],
    int numstacked,
    enum item sortitem,
    enum sort_order order);</code></pre><p>The above functions and structures are generic but the specific named_interface would also be part of any identifiers. For example, ‘procps_new’ would actually be ‘procps_meminfo_new’ and ‘info’ would really be ‘diskstats_info’, etc.</p><p>The same named_interface is used in each header file name with an appended ‘.h’ suffix.</p><p>Link with -lproc2.</p><h2>DESCRIPTION</h2> <h3>Overview</h3>
<p>Central to these interfaces is a simple ‘result’ structure reflecting an ‘item’ plus its value (in a union with standard C language types as members). All ‘result’ structures are automatically allocated and provided by the library.</p>
<p>By specifying an array of ‘items’, these structures can be organized as a ‘stack’, potentially yielding many results with a single function call. Thus, a ‘stack’ can be viewed as a variable length record whose content and order is determined solely by the user.</p>
<p>As part of each interface there are two unique enumerators. The ‘noop’ and ‘extra’ items exist to hold user values. They are never set by the library, but the ‘extra’ result will be zeroed with each library interaction.</p>
<p>The <b>named_interface</b> header file will be an essential document during user program development. There you will find available items, their return type (the ‘result’ struct member name) and the source for such values. Additional enumerators and structures are also documented there.</p> <h3>Usage</h3>
<p>The following would be a typical sequence of calls to these interfaces.</p>

<pre>1. <b>procps_new()</b>
2. <b>procps_get()</b>, <b>procps_select()</b> or <b>procps_reap()</b>
3. <b>procps_unref()</b></pre>
<p>The <b>get</b> function is used to retrieve a ‘result’ structure for a single ‘item’. Alternatively, a <b>GET</b> macro is available when only the return value is of interest.</p>
<p>The <b>select</b> function can retrieve multiple ‘result’ structures in a single ‘stack’.</p>
<p>For unpredictable variable outcomes, the <b>diskstats</b>, <b>slabinfo</b> and <b>stat</b> interfaces export a <b>reap</b> function. It is used to retrieve multiple ‘stacks’ each containing multiple ‘result’ structures. Optionally, a user may choose to <b>sort</b> those results.</p>
<p>To exploit any ‘stack’, and access individual ‘result’ structures, a <i>relative_enum</i> is required as shown in the <b>VAL</b> macro defined in the header file. Such values could be hard coded as: 0 through numitems-1. However, this need is typically satisfied by creating your own enumerators corresponding to the order of the ‘items’ array.</p> <h3>Caveats</h3>
<p>The <b>new</b>, <b>ref</b>, <b>unref</b>, <b>get</b> and <b>select</b> functions are available in all five interfaces.</p>
<p>For the <b>new</b> and <b>unref</b> functions, the address of an <i>info</i> struct pointer must be supplied. With <b>new</b> it must have been initialized to NULL. With <b>unref</b> it will be reset to NULL if the reference count reaches zero.</p>
<p>In the case of the <b>diskstats</b> interface, a <i>name</i> parameter on the <b>get</b> and <b>select</b> functions identifies a disk or partition name</p>
<p>For the <b>stat</b> interface, a <i>what</i> parameter on the <b>reap</b> function identifies whether data for just CPUs or both CPUs and NUMA nodes is to be gathered.</p>
<p>When using the <b>sort</b> function, the parameters <i>stacks</i> and <i>numstacked</i> would normally be those returned in the ‘reaped’ structure.</p> <h2>RETURN VALUE</h2> <h3>Functions Returning an ‘int’</h3>
<p>An error will be indicated by a negative number that is always the inverse of some well known errno.h value.</p>
<p>Success is indicated by a zero return value. However, the <b>ref</b> and <b>unref</b> functions return the current <i>info</i> structure reference count.</p> <h3>Functions Returning an ‘address’</h3>
<p>An error will be indicated by a NULL return pointer with the reason found in the formal errno value.</p>
<p>Success is indicated by a pointer to the named structure.</p> <h2>DEBUGGING</h2>
<p>To aid in program development, there is a provision that can help ensure ‘result’ member references agree with library expectations. It assumes that a supplied macro in the header file is used to access the ‘result’ value.</p>
<p>This feature can be activated through either of the following methods and any discrepancies will be written to <b>stderr</b>.</p>
<dl> 
<dt>1)</dt> 
<dd>Add CFLAGS='-DXTRA_PROCPS_DEBUG' to any other ./configure options employed.</dd> 
<dt>2)</dt> 
<dd>Add #include &lt;libproc2/xtra-procps-debug.h&gt; to any program <i>after</i> the named interface includes.</dd>
</dl>
<p>This verification feature incurs substantial overhead. Therefore, it is important that it <i>not</i> be activated for a production/release build.</p> <h2>SEE ALSO</h2>
<p><b>procps_misc</b>(3), <b>procps_pids</b>(3), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</p>

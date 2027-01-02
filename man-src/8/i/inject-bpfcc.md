---
title: "inject-bpfcc(8)"
name: "inject-bpfcc"
section: "8"
letter: "i"
url: "/docs/linux/man/8-inject-bpfcc/"
description: "inject – injects appropriate error into function if input call chain and predicates are satisfied. Uses Linux eBPF/bcc."
---

<p>inject – injects appropriate error into function if input call chain and predicates are satisfied. Uses Linux eBPF/bcc.</p>

 <h2>SYNOPSIS</h2>
<pre><code>inject -h [-I header] [-P probability] [-v] [-c count] &lt;mode&gt; &lt;spec&gt;</code></pre><h2>DESCRIPTION</h2>
<p>inject injects errors into specified kernel functionality when a given call chain and associated predicates are satisfied.</p>
<p>WARNING: This tool injects failures into key kernel functions and may crash the kernel. You should know what you're doing if you're using this tool.</p>
<p>This makes use of a Linux 4.16 feature (bpf_override_return())</p>
<p>Since this uses BPF, only the root user can use this tool.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-v</dt> 
<dd>Display the generated BPF program, for debugging or modification.</dd> 
<dt>-I header</dt> 
<dd>Necessary headers to be included.</dd> 
<dt>-P probability</dt> 
<dd>Optional probability of failure, default 1.</dd> 
<dt>-c count</dt> 
<dd>Number of errors to inject before stopping, default never stops.   </dd>
</dl> <h2>MODE</h2>
<dl> 
<dt><b>kmalloc</b></dt> 
<dd>Make the following function indicate failure</dd>
</dl>
<p>int should_failslab(struct kmem_cache *s, gfp_t gfpflags)</p>

<dl> 
<dt><b>bio</b></dt> 
<dd>Make the following function indicate failure</dd>
</dl>
<p>int should_fail_bio(struct bio *bio)</p>

<dl> 
<dt><b>alloc_page</b></dt> 
<dd>Make the following function indicate failure</dd>
</dl>
<p>bool should_fail_alloc_page(gfp_t gfp_mask, unsigned int order)</p>

 <h2>SPEC</h2>
<p><b>FUNCTION([ARGS])[(TEST)] [=&gt; ...]</b></p>
<p>A list of predicates separated by &quot;=&gt;&quot;. A predicate is a function signature (name and arguments) in a call stack and a test on the function's arguments.</p>
<p>Missing predicates are implicitly true. Missing tests are implicitly true. Specifying the function arguments is optional if the test does not use them. If the error injection function is not listed as the first predicate, it is implicitly added.</p>
<p>Functions are listed in the reverse order that they are called, ie. if a() calls b(), the spec would be &quot;b() =&gt; a()&quot;.</p>

 <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, CONFIG_BPF_KPROBE_OVERRIDE, bcc</p>

 <h2>EXAMPLES</h2>
<pre>inject kmalloc -v 'SyS_mount()'
</pre>

<pre>inject kmalloc -v 'mount_subtree() =&gt; btrfs_mount()'
</pre>

<pre>inject -P 0.5 -c 100 alloc_page &quot;should_fail_alloc_page(gfp_t gfp_mask, unsigned int order) (order == 1) =&gt; qlge_refill_bq()&quot;
</pre>
<p>Please see the output of '-h' and tools/inject_example.txt for more examples.</p>

 <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>

 <h2>OS</h2>
<p>Linux</p>

 <h2>STABILITY</h2>
<p>Unstable - in development.</p>

 <h2>AUTHOR</h2>
<p>Howard McLauchlan</p>

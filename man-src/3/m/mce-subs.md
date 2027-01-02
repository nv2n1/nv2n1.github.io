---
title: "MCE::Subs(3)"
name: "mce-subs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-subs/"
description: "MCE::Subs – Exports functions mapped directly to MCE methods"
---

<p>MCE::Subs – Exports functions mapped directly to MCE methods</p> <h2>VERSION</h2>
<p>This document describes MCE::Subs version 1.902</p> <h2>SYNOPSIS</h2>
<pre><code> use MCE::Subs;  ## Exports manager and worker functions only
                 ## Getter functions are not exported by default
 use MCE::Subs qw( :getter  );  ## All, including getter functions
 use MCE::Subs qw( :manager );  ## Exports manager functions only
 use MCE::Subs qw( :worker  );  ## Exports worker functions only
 use MCE::Subs qw( :getter :worker );  ## Excludes manager functions</code></pre><h2>DESCRIPTION</h2>
<p>This module exports functions mapped to MCE methods. All exported functions are prototyped, therefore allowing one to call them without using parentheses.</p>

<pre> use MCE::Subs qw( :worker );
 sub user_func {
    my $wid = MCE-&gt;wid;
    mce_say &quot;A: $wid&quot;;
    mce_sync;
    mce_say &quot;B: $wid&quot;;
    mce_sync;
    mce_say &quot;C: $wid&quot;;
    mce_sync;
    return;
 }
 MCE-&gt;new(
    max_workers =&gt; 24, user_func =&gt; \&amp;user_func
 );
 mce_run 0 for (1..100);   ## 0 means do not shutdown after running
</pre>
<p>For the next example, we only want the worker functions to be exported due to using MCE::Map, which takes care of creating a MCE instance and running.</p>

<pre> use MCE::Map;
 use MCE::Subs qw( :worker );
 ## The following serializes output to STDOUT and gathers $_ to @a.
 ## mce_say displays $_ when called without arguments.
 my @a = mce_map { mce_say; $_ } 1 .. 100;
 print scalar @a, &quot;\n&quot;;
</pre>
<p>Unlike the native Perl functions, printf, print, and say methods require the comma after the glob reference or file handle.</p>

<pre> MCE-&gt;printf(\*STDERR, &quot;%s\n&quot;, $error_msg);
 MCE-&gt;print(\*STDERR, $error_msg, &quot;\n&quot;);
 MCE-&gt;say(\*STDERR, $error_msg);
 MCE-&gt;say($fh, $error_msg);
 mce_printf \*STDERR, &quot;%s\n&quot;, $error_msg;
 mce_print \*STDERR, $error_msg, &quot;\n&quot;;
 mce_say \*STDERR, $error_msg;
 mce_say $fh, $error_msg;
</pre> <h2>FUNCTIONS for the MANAGER PROCESS via ( :manager )</h2>
<p>MCE methods are described in MCE::Core.</p>
<ul> <li>mce_abort</li> <li>mce_do</li> <li>mce_forchunk</li> <li>mce_foreach</li> <li>mce_forseq</li> <li>mce_freeze</li> <li>mce_process</li> <li>mce_relay_final</li> <li>mce_restart_worker</li> <li>mce_run</li> <li>mce_print</li> <li>mce_printf</li> <li>mce_say</li> <li>mce_send</li> <li>mce_shutdown</li> <li>mce_spawn</li> <li>mce_status</li> <li>mce_thaw</li>
</ul> <h2>FUNCTIONS for MCE WORKERS via ( :worker )</h2>
<p>MCE methods are described in MCE::Core.</p>
<ul> <li>mce_abort</li> <li>mce_do</li> <li>mce_exit</li> <li>mce_freeze</li> <li>mce_gather</li> <li>mce_last</li> <li>mce_next</li> <li>mce_print</li> <li>mce_printf</li> <li>mce_relay</li> <li>mce_relay_recv</li> <li>mce_say</li> <li>mce_sendto</li> <li>mce_sync</li> <li>mce_thaw</li> <li>mce_yield</li>
</ul> <h2>GETTERS for MCE ATTRIBUTES via ( :getter )</h2>
<p>MCE methods are described in MCE::Core.</p>
<ul> <li>mce_chunk_id</li> <li>mce_chunk_size</li> <li>mce_max_retries</li> <li>mce_max_workers</li> <li>mce_pid</li> <li>mce_seed</li> <li>mce_sess_dir</li> <li>mce_task_id</li> <li>mce_task_name</li> <li>mce_task_wid</li> <li>mce_tmp_dir</li> <li>mce_user_args</li> <li>mce_wid</li>
</ul> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>

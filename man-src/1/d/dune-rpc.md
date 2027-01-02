---
title: "dune-rpc(1)"
name: "dune-rpc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-rpc/"
description: "dune-rpc – Dune's RPC mechanism. Experimental."
---

<p>dune-rpc – Dune's RPC mechanism. Experimental.</p> <h2>SYNOPSIS</h2>
<pre><code>dune rpc COMMAND …</code></pre><h2>DESCRIPTION</h2>
<p>This is experimental. do not use</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>build</b> [<i>OPTION</i>]… [<i>TARGET</i>]…</dt> 
<dd>build a given target (requires dune to be running in passive watching mode)</dd> 
<dt><b>flush-file-watcher</b> [<i>OPTION</i>]…</dt> 
<dd>Flush pending file watcher notifications in a running watch server.</dd> 
<dt><b>ping</b> [<i>OPTION</i>]…</dt> 
<dd>Ping the build server running in the current directory. Passing the --wait flag allows the command to wait for a connection to the server.</dd> 
<dt><b>status</b> [<i>OPTION</i>]…</dt> 
<dd>show active connections</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>MORE HELP</h2>
<p>Use `<b>dune</b> <i>COMMAND</i> --help' for help on a single command.</p> <h2>EXIT STATUS</h2>
<p><b>dune rpc</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p> <h2>SEE ALSO</h2>
<p>dune(1)</p>

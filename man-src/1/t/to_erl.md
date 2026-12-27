---
title: "to_erl(1)"
name: "to_erl"
section: "1"
letter: "t"
url: "/docs/linux/man/1-to_erl/"
description: "to_erl – Attach to a running Erlang runtime system, started with run_erl"
---

<p>to_erl – Attach to a running Erlang runtime system, started with run_erl</p> <h2>DESCRIPTION</h2>
<p>This program is used to attach to a running Erlang runtime system, started with run_erl.</p>
 <h2>USAGE</h2>
<p>to_erl [pipe_name | pipe_dir] <br/>
</p>
<p>To disconnect it from the Erlang shell without exiting the Erlang system, type Ctrl-D.</p>
<p>The <i>to_erl</i> program arguments are:</p> <dl> 
<dt><b>pipe_name:</b></dt> 
<dd>Name of the pipe where to attach. It defaults to <i>/tmp/erlang.pipe.N</i>.</dd> 
<dt><b>pipe_dir:</b></dt> 
<dd>Directory name where to search for the named pipe to attach. It defaults to <i>/tmp</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>run_erl(1), start_embedded(1)</p>

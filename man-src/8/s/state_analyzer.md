---
title: "state_analyzer(8)"
name: "state_analyzer"
section: "8"
letter: "s"
url: "/docs/linux/man/8-state_analyzer/"
description: "state_analyzer – Explores and queries the fileserver state database interactively"
---

<p>state_analyzer – Explores and queries the fileserver state database interactively</p> <h2>SYNOPSIS</h2>
<pre><code>state_analyzer [state dump file | -h]</code></pre><h2>DESCRIPTION</h2>
<p>The demand-attach file server makes host / callback information persistent. On shutdown, the state is saved to database <b>fsstate.dat</b>(5). On startup, the state is read, verified and restored. This allows for file server shutdowns or restarts without breaking all callbacks (an operation that could otherwise take a long time).</p>
<p><b>state_analyzer</b> interactively explores and queries the saved state database, <b>fsstate.dat</b>(5).</p>
<p>This command is only supported on the demand-attach file server. It operates at an extremely low-level and hence requires detailed knowledge of the OpenAFS architecture and code.</p> <h2>COMMANDS</h2>
<p><b>state_analyzer</b> supports the following interactive commands:</p>
<dl> 
<dt><b>h &lt;...</b>&gt; -- host menu</dt> 

</dl> <ul> <li><b>hdr</b> -- display the host_state_header struct</li> <li><b>first</b> -- display the first host</li> <li><b>prev</b> -- display the previous host</li> <li><b>this</b> -- display this host</li> <li><b>next</b> -- display the next host</li> <li><b>last</b> -- display the last host</li> <li><b>dump</b> -- display all hosts</li>
</ul> 
<dl> 
<dt><b>fe &lt;...</b>&gt; -- FileEntry menu</dt> 

</dl> <ul> <li><b>hdr</b> -- display the callback_state_header struct</li> <li><b>first</b> -- display the first FE</li> <li><b>prev</b> -- display the previous FE</li> <li><b>this</b> -- display this FE</li> <li><b>next</b> -- display the next FE</li> <li><b>last</b> -- display the last FE</li> <li><b>dump</b> -- display all FEs</li> <li><b>timeout</b> -- display the timeout queue heads</li> <li><b>hash</b> -- display the file entry hash buckets</li> <li><b>find by index </b><b><i>id</i></b> -- find an fe by its array index</li> <li><b>find by fid </b><b><i>(vol,vnode,unique)</i></b> -- find an fe by its AFSFid</li>
</ul> 
<dl> 
<dt><b>cb &lt;...</b>&gt; -- CallBack menu</dt> 

</dl> <ul> <li><b>hdr</b> -- display the callback_state_entry_header struct</li> <li><b>first</b> -- display the first CB</li> <li><b>prev</b> -- display the previous CB</li> <li><b>this</b> -- display this CB</li> <li><b>next</b> -- display the next CB</li> <li><b>last</b> -- display the last CB</li> <li><b>dump</b> -- display all CBs</li>
</ul> 
<dl> 
<dt><b>hexdump [offset [len]]</b> -- hex dump raw data</dt> 
 
<dt><b>quit</b> -- quit current menu</dt> 
 
<dt><b>exit</b> -- exit debugger</dt> 
 
<dt><b>help</b> -- help message</dt> 

</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have read access to the file server state database, <i>fsstate.dat</i>. Usually, this means that the issuer must be the local superuser &quot;root&quot; on the file server machine.</p> <h2>SEE ALSO</h2>
<p><b>fsstate.dat</b>(5), <b>fssync-debug</b>(8), <b>salvsync-debug</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Davor Ocelic &lt;docelic@spinlocksolutions.com&gt;</p>
<p>This documentation is covered by the IBM Public License Version 1.0. This man page was written by Davor Ocelic for OpenAFS, based on documentation from Tom Keiser, Steven Jenkins and others.</p>

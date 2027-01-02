---
title: "nix-store(1)"
name: "nix-store"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix-store/"
description: "nix-store – manipulate or query the Nix store"
---

<p>nix-store - manipulate or query the Nix store</p> <h2>Synopsis</h2>
<pre><code>nix-store operation [options…] [arguments…] [--option name value] [--add-root path]</code></pre><h2>Description</h2>
<p>The command nix-store performs primitive operations on the Nix store. You generally do not need to run this command manually.</p>
<p>nix-store takes exactly one <i>operation</i> flag which indicates the subcommand to be performed. The following operations are available:</p>
<ul> <li><b></b>--realise  </li> <li><b></b>--serve  </li> <li><b></b>--gc  </li> <li><b></b>--delete  </li> <li><b></b>--query  </li> <li><b></b>--add  </li> <li><b></b>--add-fixed  </li> <li><b></b>--verify  </li> <li><b></b>--verify-path  </li> <li><b></b>--repair-path  </li> <li><b></b>--dump  </li> <li><b></b>--restore  </li> <li><b></b>--export  </li> <li><b></b>--import  </li> <li><b></b>--optimise  </li> <li><b></b>--read-log  </li> <li><b></b>--dump-db  </li> <li><b></b>--load-db  </li> <li><b></b>--print-env  </li> <li><b></b>--generate-binary-cache-key</li>
</ul>
<p>These pages can be viewed offline:</p>
<dl> 
<dt>•</dt> 
<dd>man nix-store-&lt;operation&gt;.</dd>
<dd>Example: man nix-store-realise</dd></dl>
<dl> 
<dt>•</dt> 
<dd>nix-store --help --&lt;operation&gt;</dd>
<dd>Example: nix-store --help --realise</dd></dl>

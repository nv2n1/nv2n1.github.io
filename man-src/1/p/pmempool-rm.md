---

title: "pmempool-rm(1)"
name: "pmempool-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-rm/"
description: "pmempool-rm – remove a persistent memory pool"
---

<p><b>pmempool-rm</b> - remove a persistent memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ pmempool rm [&lt;options&gt;] &lt;file&gt;..
    </pre> </dd>
</dl><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool rm</b> command removes each specified file. If the specified file is a pool set file, all pool files (single-file pool or part files) are removed. By default the <b>pmempool rm</b> does not remove pool set files. All pool files are removed using <b><a href="/docs/linux/man/3-unlink/">unlink</a></b>(3) call, except the pools created on <b>device dax</b> which are zeroed instead. If specified file does not exist the <b>pmempool rm</b> command terminates with an error code. By default it prompts before removing <i>write-protected</i> files. See <b>EXAMPLES</b> section for example usage of the <i>rm</i> command.</p> <h3>Available options:</h3>
<p>-h, --help</p>
<p>Print help message</p>
<p>-v, --verbose</p>
<p>Be verbose and print all removing files.</p>
<p>-s, --only-pools</p>
<p>Remove only pool files and do not remove pool set files (default behaviour).</p>
<p>-a, --all</p>
<p>Remove all pool set files.</p>
<p>-l, --local</p>
<p>Remove local pool set files.</p>
<p>-f, --force</p>
<p>Remove all specified files, ignore nonexistent files, never prompt.</p>
<p>-i, --interactive</p>
<p>Prompt before removing every single file.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>$ pmempool rm pool.obj pool.blk
    </pre> </dd>
</dl>
<p>Remove specified pool files.</p>
<dl> 
 
<dd> <pre>$ pmempool rm pool.set
    </pre> </dd>
</dl>
<p>Remove all pool files from the “pool.set”, do not remove <i>pool.set</i> itself.</p>
<dl> 
 
<dd> <pre>$ pmempool rm -a pool.set
    </pre> </dd>
</dl>
<p>Remove all pool files from the “pool.set”.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>

---
title: "dnf5-repomanage(8)"
name: "dnf5-repomanage"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-repomanage/"
description: "dnf5-repomanage – Repomanage Command"
---

<p>dnf5-repomanage – Repomanage Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 [GLOBAL OPTIONS] repomanage [OPTIONS] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>repomanage</i> prints newest or older packages in a repository specified by <i>&lt;path&gt;</i> for easy piping to xargs or similar programs. In case <i>&lt;path&gt;</i> doesn't contain <i>repodata/repomd.xml</i>, it is searched for rpm packages which are then used instead. If the repodata are present, <i>repomanage</i> uses them as the source of truth, it doesn't verify that they match the present rpm packages. In fact, <i>repomanage</i> can run with just the repodata, no rpm packages are needed.</p>
<p>If <i>&lt;path&gt;</i> specifies remote url, <i>repomanage</i> attempts to download the remote repodata into a temporary directory and use them.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--new</b></b></dt> 
<dd> <pre>Print N newest packages for each name.arch (default).</pre>  </dd> 
<dt><b><b>--old</b></b></dt> 
<dd> <pre>Print all packages except the N newest for each name.arch</pre>  </dd> 
<dt><b><b>-k &lt;N&gt;</b>, <b>--keep &lt;N&gt;</b></b></dt> 
<dd> <pre>Set package count N for --new and --old (default: 1)</pre>  </dd> 
<dt><b><b>-s</b>, <b>--space</b></b></dt> 
<dd> <pre>Print packages separated by spaces instead of new lines</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf repomanage --new .</b></b></dt> 
<dd> <pre>Display newest packages in current repository (directory).</pre>  </dd> 
<dt><b><b>dnf repomanage --new --keep 2 ~/</b></b></dt> 
<dd> <pre>Display 2 newest versions of each package in &quot;home&quot; directory.</pre>  </dd> 
<dt><b><b>dnf repomanage --old --space .</b></b></dt> 
<dd> <pre>Display all but the newest packages separated by space in current repository (directory).</pre>  </dd> 
<dt><b><b>dnf repomanage http://download.example/repo/</b></b></dt> 
<dd> <pre>Download the repository metadata into a temporary directory, load them and display the newest packages.</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>

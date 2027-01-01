---
title: "stg-completion(1)"
name: "stg-completion"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-completion/"
description: "stg-completion – Support for shell completions"
---

<p>stg-completion – Support for shell completions</p> <h2>SYNOPSIS</h2>
<pre><code>stg completion bash [OPTIONS]
stg completion fish [OPTIONS]
stg completion zsh [OPTIONS]
stg completion list aliases [OPTIONS]
stg completion list commands [OPTIONS]
stg completion list commands-and-aliases [OPTIONS]
stg completion list help aliases
stg completion list help commands
stg completion list help commands-and-aliases
stg completion list help help
stg completion man [OPTIONS]
stg completion help bash
stg completion help fish
stg completion help zsh
stg completion help list aliases
stg completion help list commands
stg completion help list commands-and-aliases
stg completion help man
stg completion help help</code></pre><h2>DESCRIPTION</h2>
<p>Support completions for bash, fish, and zsh. Also provides <i>stg completion list</i> command for dynamically introspecting StGit’s commands and aliases.</p> <h2>COMMANDS</h2>
<p>bash</p>
<p>Generate bash completion script</p>
<p>fish</p>
<p>Generate fish shell completion script</p>
<p>zsh</p>
<p>Generate zsh completion script</p>
<p>list aliases</p>
<p>List aliases</p>
<p>list commands</p>
<p>List StGit commands</p>
<p>list commands-and-aliases</p>
<p>List StGit commands and aliases</p>
<p>man</p>
<p>Generate man pages in asciidoc format. The generated asciidoc files may be further processed by asciidoc or asciidoctor to produce roff, html, or other output formats.</p><p>One file is generated for each <b>stg</b> command. The output directory defaults to the current directory, but may be specified with <i>--output</i>. The output files are named <b>stg-&lt;command&gt;.txt</b>.</p> <h2>OPTIONS</h2>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output to &lt;path&gt;</p> <h3>BASH OPTIONS</h3>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output completion script to &lt;path&gt;</p> <h3>FISH OPTIONS</h3>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output completion script to &lt;path&gt;</p> <h3>ZSH OPTIONS</h3>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output completion script to &lt;path&gt;</p> <h3>LIST ALIASES OPTIONS</h3>
<p>--show-expansion</p>
<p>Show alias expansion</p>
<p>--style=(name-only|asciidoc|fish|zsh)</p>
<p>Choose output format style</p>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output to &lt;path&gt;</p> <h3>LIST COMMANDS OPTIONS</h3>
<p>--style=(name-only|asciidoc|fish|zsh)</p>
<p>Choose output format style</p>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output to &lt;path&gt;</p> <h3>LIST COMMANDS-AND-ALIASES OPTIONS</h3>
<p>--style=(name-only|asciidoc|fish|zsh)</p>
<p>Choose output format style</p>
<p>-o &lt;path&gt;, --output=&lt;path&gt;</p>
<p>Output to &lt;path&gt;</p> <h3>MAN OPTIONS</h3>
<p>-o &lt;dir&gt;, --output=&lt;dir&gt;</p>
<p>Output man pages to &lt;dir&gt;</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>

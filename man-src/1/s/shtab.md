---
title: "shtab(1)"
name: "shtab"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtab/"
description: "shtab – Automagic shell tab completion for Python CLI applications"
---

<p>shtab – Automagic shell tab completion for Python CLI applications</p>
 <h2>SYNOPSIS</h2>
<pre><code>shtab [OPTIONS] PARSER</code></pre><h2>DESCRIPTION</h2>
<p><b>shtab</b> automatically generates shell tab completion scripts for Python CLI applications. It processes an <b>argparse.ArgumentParser</b> object (or a function returning one) to generate a tab completion script for your shell.</p>
<p>The generated completion scripts support bash, zsh, and tcsh shells.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>parser</b></dt> 
<dd>Importable parser (or function returning parser) in the format <i>module.parser_object</i> or <i>module.function_returning_parser</i>.  </dd> 
<dt><b>-s</b>, <b>--shell</b>=<i>SHELL</i></dt> 
<dd>Target shell for completion script. Supported shells: <b>bash</b>, <b>zsh</b>, <b>tcsh</b>. Default: <b>bash</b>.  </dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Output file path. Use <b>-</b> for stdout (default).  </dd> 
<dt><b>--prefix</b>=<i>PREFIX</i></dt> 
<dd>Prepend this prefix to generated functions to avoid naming clashes.  </dd> 
<dt><b>--preamble</b>=<i>TEXT</i></dt> 
<dd>Prepend this text to the generated script.  </dd> 
<dt><b>--prog</b>=<i>PROGRAM</i></dt> 
<dd>Custom program name (overrides the parser's <b>prog</b> attribute).  </dd> 
<dt><b>-u</b>, <b>--error-unimportable</b></dt> 
<dd>Raise errors if the specified parser is not found in <b>$PYTHONPATH</b>. By default, import errors are silently ignored.  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable debug logging.  </dd> 
<dt><b>--print-own-completion</b>=<i>SHELL</i></dt> 
<dd>Print shtab's own completion script for the specified shell.  </dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.  </dd>
</dl> <h2>USAGE</h2>
<p>There are two ways of using <b>shtab</b>:</p>
 <h3>CLI Usage</h3>
<p>Use <b>shtab</b>'s own CLI interface for external applications. This may not require any code modifications. End-users execute:</p> <p><b>shtab your_cli_app.your_parser_object</b></p>  <h3>Library Usage</h3>
<p>Integrate <b>shtab</b> as a library into your CLI application. This adds a couple of lines to your application. End-users execute:</p> <p><b>your_cli_app --print-completion {bash,zsh,tcsh}</b></p><p>or</p><p><b>your_cli_app completion {bash,zsh,tcsh}</b></p>  <h2>EXAMPLES</h2> <h3>Bash completion</h3>
<p>Generate and install bash completion for an application:</p> <p><b>shtab --shell=bash myapp.main.get_parser | sudo tee &quot;$BASH_COMPLETION_COMPAT_DIR&quot;/myapp</b></p>  <h3>Zsh completion</h3>
<p>Generate and install zsh completion (note the underscore prefix):</p> <p><b>shtab --shell=zsh myapp.main.get_parser | sudo tee /usr/local/share/zsh/site-functions/_myapp</b></p>  <h3>Tcsh completion</h3>
<p>Generate and install tcsh completion:</p> <p><b>shtab --shell=tcsh myapp.main.get_parser | sudo tee /etc/profile.d/myapp.completion.csh</b></p>  <h3>Eager bash completion</h3>
<p>Automatically update completions each time a terminal is opened:</p> <p><b>echo 'eval &quot;$(shtab --shell=bash myapp.main.get_parser)&quot;' &gt;&gt; ~/.bash_completion</b></p>  <h3>Eager zsh completion</h3>
<p>Add to <b>~/.zshrc</b>:</p> <p><b>mkdir -p ~/.zsh/completions</b></p>
<p><b>fpath=($fpath ~/.zsh/completions)</b></p>
<p><b>shtab --shell=zsh myapp.main.get_parser -o ~/.zsh/completions/_myapp</b></p>  <h3>Custom program name</h3>
<p>Override the program name in the generated completion:</p> <p><b>shtab --prog=myprog myapp.main.get_parser</b></p>  <h2>SEE ALSO</h2>
<p><b>argparse</b>(3), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1), <b><a href="/docs/linux/man/1-tcsh/">tcsh</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>shtab</b> was written by the tqdm team.</p>

---
title: "alr-exec(1)"
name: "alr-exec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-exec/"
description: "alr-exec – Run the given command in the alire project context"
---

<p>alr-exec – Run the given command in the alire project context</p> <h2>SYNOPSIS</h2>
<pre><code>alr exec [options] [-P?] [--] &lt;executable/script&gt; [&lt;switches and arguments&gt;]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-P<i>[ARG]</i></dt> 
<dd>Add &quot;-P &lt;PROJECT_FILE&gt;&quot; to the command switches</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>-c, --config=<i>ARG</i></dt> 
<dd>Override configuration folder location</dd> 
<dt>-f, --force</dt> 
<dd>Keep going after a recoverable troublesome situation</dd> 
<dt>-h, --help</dt> 
<dd>Display general or command-specific help</dd> 
<dt>-n, --non-interactive</dt> 
<dd>Assume default answers for all user prompts</dd> 
<dt>--no-color</dt> 
<dd>Disables colors in output</dd> 
<dt>--no-tty</dt> 
<dd>Disables control characters in output</dd> 
<dt>--prefer-oldest</dt> 
<dd>Prefer oldest versions instead of newest when resolving dependencies</dd> 
<dt>--version</dt> 
<dd>Displays version and exits</dd> 
<dt>-q</dt> 
<dd>Limit output to errors</dd> 
<dt>-v</dt> 
<dd>Be more verbose (use twice for extra detail)</dd> 
<dt>-d, --debug[]</dt> 
<dd>Enable debug-specific log messages</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Alr sets up the environment variables (GPR_PROJECT_PATH, PATH, etc.) and then spawns the given command.</p>
<p>This can be used to run tools or scripts on Alire projects. The <i>-P</i> switch can be used to ask Alire to insert a <i>-P &lt;PROJECT_FILE&gt;</i> switch to the command arguments. <i>-P</i> takes an optional position argument to specify where to insert the extra switch. <i>-P1</i> means first position, <i>-P2</i> second position, etc. <i>-P-1</i> means last position, <i>-P-2</i> penultimate position, etc. <i>-P</i> equals <i>-P1</i>. For example &quot;alr exec -P2 <i>--</i> python3 main.py arg1&quot; will run the following command: [&quot;python3&quot;, &quot;main.py&quot;, <i>-P</i>, &quot;crate.gpr&quot;, &quot;arg1&quot;]</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-action(1)</i>, <i>alr-build(1)</i>, <i>alr-clean(1)</i>, <i>alr-dev(1)</i>, <i>alr-edit(1)</i>, <i>alr-run(1)</i>, <i>alr-test(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>

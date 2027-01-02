---
title: "Analizo::Command::tree_evolution(3)"
name: "analizo-command-tree_evolution"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-tree_evolution/"
description: "analizo-tree-evolution – watch the evolution of the source code"
---

<p>analizo-tree-evolution – watch the evolution of the source code</p> <h2>USAGE</h2>
<pre>  analizo tree-evolution [OPTIONS]
</pre> <h2>DESCRIPTION</h2>
<p>Watch the evolution of the source code tree in a Git repository.</p>
<p>When run inside a Git repository, <b>analizo tree-evolution</b> will output all different sets of directories found in the project's history. For each commit in which a new directory was added or removed, you will have the commit hash and a snapshot of the source code tree at that commit.</p>
<p>For example, consider the following sample execution of <b>analizo</b> <b>tree-evolution</b> against a sample Git repository:</p>

<pre>  $ analizo tree-evolution
  # 073290fbad0254793bd3ecfb97654c04368d0039
  src
  # 85f7db08f7b7b0b62e3c0023b2743d529b0d5b4b
  src
  src/input
  # f41cf7d0351e812285efd60c6d957c330b1f61a1
  src
  src/input
  src/output
</pre>
<p>The output shows us the following information:</p>
<ul> <li>Commit <i>073290fbad0254793bd3ecfb97654c04368d0039</i> was the first commit in the project, and back then the project had a &quot;src&quot; directory.</li> <li>In commit <i>85f7db08f7b7b0b62e3c0023b2743d529b0d5b4b</i>, a directory called src/input was added to the tree.</li> <li>Finally, commit <i>f41cf7d0351e812285efd60c6d957c330b1f61a1</i> introduced another directory called src/output.</li>
</ul>
<p>analizo tree-evolution is part of the analizo suite.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--language LANGUAGE, -l LANGUAGE</dt> 
<dd>Filters the source tree by language. When determining the contents of the source tree, only consider directories that contain files that match the expected file extensions for LANGUAGE. <p>LANGUAGE can be one of <i>c</i>, <i>cpp</i> and <i>java</i>. The default behaviour is to consider all files in the repository.</p> </dd>
</dl> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>

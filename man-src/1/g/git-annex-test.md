---
title: "git-annex-test(1)"
name: "git-annex-test"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-test/"
description: "git-annex-test – run built-in test suite"
---

<p>git-annex-test – run built-in test suite</p> <h2>SYNOPSIS</h2>
<pre><code>git annex test</code></pre><h2>DESCRIPTION</h2>
<p>This runs git-annex's built-in test suite.</p>
<p>The test suite runs in the <b>.t</b> subdirectory of the current directory.</p>
<p>It can be useful to run the test suite on different filesystems, or to verify your local installation of git-annex.</p> <h2>OPTIONS</h2>
<p>There are several options, provided by Haskell's tasty test framework. Pass --help for details about those.</p>
<dl> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>How many tests to run in parallel. The default is &quot;cpus&quot;, which will runs one job per CPU core.</dd> 
<dt><b>--keep-failures</b></dt> 
<dd>When there are test failures, leave the <b>.t</b> directory populated with repositories that demonstate the failures, for later analysis.</dd> 
<dt><b>--test-git-config name=value</b></dt> 
<dd>The test suite prevents git from reading any git configuration files. Usually it is a good idea to run the test suite with a standard git configuration. However, this option can be useful to see what effect a git configuration setting has on the test suite.</dd> 
 
<dd>Some configuration settings will break the test suite, in ways that are due to a bug in git-annex. But it is possible that changing a configuration can find a legitimate bug in git-annex.</dd> 
 
<dd>One valid use of this is to change a git configuration to a value that is planned to be the new default in a future version of git.</dd> 
 
<dd>Also, some things can only be tested with a git configuration. For example, annex.shared-sop-command has to be set for the test suite to test using that command.</dd> 
<dt><b>--test-debug</b></dt> 
<dd>Normally output of commands run by the test suite is hidden, so even when annex.debug or --debug is enabled, it will not be displayed. This option makes the full output of commands run by the test suite be displayed. It also makes the test suite run git-annex with --debug.</dd> 
 
<dd>It's a good idea to use <b>-J1</b> in combinaton with this, otherwise the output of concurrent tests will be mixed together.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-testremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

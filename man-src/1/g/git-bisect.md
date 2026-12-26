---

title: "git-bisect(1)"
name: "git-bisect"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-bisect/"
description: "git-bisect – Use binary search to find the commit that introduced a bug"
---

<p>git-bisect – Use binary search to find the commit that introduced a bug</p> <h2>SYNOPSIS</h2>
<pre><code>git bisect start [--term-(bad|new)=&lt;term-new&gt; --term-(good|old)=&lt;term-old&gt;]
                 [--no-checkout] [--first-parent] [&lt;bad&gt; [&lt;good&gt;...]] [--] [&lt;pathspec&gt;...]
git bisect (bad|new|&lt;term-new&gt;) [&lt;rev&gt;]
git bisect (good|old|&lt;term-old&gt;) [&lt;rev&gt;...]
git bisect terms [--term-(good|old) | --term-(bad|new)]
git bisect skip [(&lt;rev&gt;|&lt;range&gt;)...]
git bisect next
git bisect reset [&lt;commit&gt;]
git bisect (visualize|view)
git bisect replay &lt;logfile&gt;
git bisect log
git bisect run &lt;cmd&gt; [&lt;arg&gt;...]
git bisect help</code></pre><h2>DESCRIPTION</h2>
<p>This command uses a binary search algorithm to find which commit in your project’s history introduced a bug. You use it by first telling it a &quot;bad&quot; commit that is known to contain the bug, and a &quot;good&quot; commit that is known to be before the bug was introduced. Then <b>git</b> <b>bisect</b> picks a commit between those two endpoints and asks you whether the selected commit is &quot;good&quot; or &quot;bad&quot;. It continues narrowing down the range until it finds the exact commit that introduced the change.</p>
<p>In fact, <b>git</b> <b>bisect</b> can be used to find the commit that changed <b>any</b> property of your project; e.g., the commit that fixed a bug, or the commit that caused a benchmark’s performance to improve. To support this more general usage, the terms &quot;old&quot; and &quot;new&quot; can be used in place of &quot;good&quot; and &quot;bad&quot;, or you can choose your own terms. See section &quot;Alternate terms&quot; below for more information.</p> <h3>Basic bisect commands: start, bad, good</h3>
<p>As an example, suppose you are trying to find the commit that broke a feature that was known to work in version <b>v2.6.13-rc2</b> of your project. You start a bisect session as follows:</p>
 <pre>$ git bisect start
$ git bisect bad                 # Current version is bad
$ git bisect good v2.6.13-rc2    # v2.6.13-rc2 is known to be good</pre> 
<p>Once you have specified at least one bad and one good commit, <b>git</b> <b>bisect</b> selects a commit in the middle of that range of history, checks it out, and outputs something similar to the following:</p>
 <pre>Bisecting: 675 revisions left to test after this (roughly 10 steps)</pre> 
<p>You should now compile the checked-out version and test it. If that version works correctly, type</p>
 <pre>$ git bisect good</pre> 
<p>If that version is broken, type</p>
 <pre>$ git bisect bad</pre> 
<p>Then <b>git</b> <b>bisect</b> will respond with something like</p>
 <pre>Bisecting: 337 revisions left to test after this (roughly 9 steps)</pre> 
<p>Keep repeating the process: compile the tree, test it, and depending on whether it is good or bad run <b>git</b> <b>bisect</b> <b>good</b> or <b>git</b> <b>bisect</b> <b>bad</b> to ask for the next commit that needs testing.</p>
<p>Eventually there will be no more revisions left to inspect, and the command will print out a description of the first bad commit. The reference <b>refs/bisect/bad</b> will be left pointing at that commit.</p> <h3>Bisect reset</h3>
<p>After a bisect session, to clean up the bisection state and return to the original <b>HEAD</b>, issue the following command:</p>
 <pre><b>git</b> <b>bisect</b> <b>reset</b></pre> 
<p>By default, this will return your tree to the commit that was checked out before <b>git</b> <b>bisect</b> <b>start</b>. (A new <b>git</b> <b>bisect</b> <b>start</b> will also do that, as it cleans up the old bisection state.)</p>
<p>With an optional argument, you can return to a different commit instead:</p>
 <pre><b>git</b> <b>bisect</b> <b>reset</b> <i>&lt;commit&gt;</i></pre> 
<p>For example, <b>git</b> <b>bisect</b> <b>reset</b> <b>bisect/bad</b> will check out the first bad revision, while <b>git</b> <b>bisect</b> <b>reset</b> <b>HEAD</b> will leave you on the current bisection commit and avoid switching commits at all.</p> <h3>Alternate terms</h3>
<p>Sometimes you are not looking for the commit that introduced a breakage, but rather for a commit that caused a change between some other &quot;old&quot; state and &quot;new&quot; state. For example, you might be looking for the commit that introduced a particular fix. Or you might be looking for the first commit in which the source-code filenames were finally all converted to your company’s naming standard. Or whatever.</p>
<p>In such cases it can be very confusing to use the terms &quot;good&quot; and &quot;bad&quot; to refer to &quot;the state before the change&quot; and &quot;the state after the change&quot;. So instead, you can use the terms &quot;old&quot; and &quot;new&quot;, respectively, in place of &quot;good&quot; and &quot;bad&quot;. (But note that you cannot mix &quot;good&quot; and &quot;bad&quot; with &quot;old&quot; and &quot;new&quot; in a single session.)</p>
<p>In this more general usage, you provide <b>git</b> <b>bisect</b> with a &quot;new&quot; commit that has some property and an &quot;old&quot; commit that doesn’t have that property. Each time <b>git</b> <b>bisect</b> checks out a commit, you test if that commit has the property. If it does, mark the commit as &quot;new&quot;; otherwise, mark it as &quot;old&quot;. When the bisection is done, <b>git</b> <b>bisect</b> will report which commit introduced the property.</p>
<p>To use &quot;old&quot; and &quot;new&quot; instead of &quot;good&quot; and bad, you must run <b>git</b> <b>bisect</b> <b>start</b> without commits as argument and then run the following commands to add the commits:</p>
 <pre><b>git</b> <b>bisect</b> <b>old</b> [<i>&lt;rev&gt;</i>]</pre> 
<p>to indicate that a commit was before the sought change, or</p>
 <pre><b>git</b> <b>bisect</b> <b>new</b> [<i>&lt;rev&gt;</i>...]</pre> 
<p>to indicate that it was after.</p>
<p>To get a reminder of the currently used terms, use</p>
 <pre><b>git</b> <b>bisect</b> <b>terms</b></pre> 
<p>You can get just the old term with <b>git</b> <b>bisect</b> <b>terms</b> <b>--term-old</b> or <b>git</b> <b>bisect</b> <b>terms</b> <b>--term-good</b>; <b>git</b> <b>bisect</b> <b>terms</b> <b>--term-new</b> and <b>git</b> <b>bisect</b> <b>terms</b> <b>--term-bad</b> can be used to learn how to call the commits more recent than the sought change.</p>
<p>If you would like to use your own terms instead of &quot;bad&quot;/&quot;good&quot; or &quot;new&quot;/&quot;old&quot;, you can choose any names you like (except existing bisect subcommands like <b>reset</b>, <b>start</b>, ...) by starting the bisection using</p>
 <pre><b>git</b> <b>bisect</b> <b>start</b> <b>--term-old</b> <i>&lt;term-old&gt;</i> <b>--term-new</b> <i>&lt;term-new&gt;</i></pre> 
<p>For example, if you are looking for a commit that introduced a performance regression, you might use</p>
 <pre>$ git bisect start --term-old fast --term-new slow</pre> 
<p>Or if you are looking for the commit that fixed a bug, you might use</p>
 <pre>$ git bisect start --term-new fixed --term-old broken</pre> 
<p>Then, use <b>git</b> <b>bisect</b> <i>&lt;term-old&gt;</i> and <b>git</b> <b>bisect</b> <i>&lt;term-new&gt;</i> instead of <b>git</b> <b>bisect</b> <b>good</b> and <b>git</b> <b>bisect</b> <b>bad</b> to mark commits.</p> <h3>Bisect visualize/view</h3>
<p>To see the currently remaining suspects in <b>gitk</b>, issue the following command during the bisection process (the subcommand <b>view</b> can be used as an alternative to <b>visualize</b>):</p>
 <pre>$ git bisect visualize</pre> 
<p>Git detects a graphical environment through various environment variables:</p>
<p><b>DISPLAY</b></p>
<p>which is set in X Window System environments on Unix systems.</p>
<p><b>SESSIONNAME</b></p>
<p>which is set under Cygwin in interactive desktop sessions.</p>
<p><b>MSYSTEM</b></p>
<p>which is set under Msys2 and Git for Windows.</p>
<p><b>SECURITYSESSIONID</b></p>
<p>which may be set on macOS in interactive desktop sessions.</p>
<p>If none of these environment variables is set, <b>git</b> <b>log</b> is used instead. You can also give command-line options such as <b>-p</b> and <b>--stat</b>.</p>
 <pre>$ git bisect visualize --stat</pre>  <h3>Bisect log and bisect replay</h3>
<p>After having marked revisions as good or bad, issue the following command to show what has been done so far:</p>
 <pre>$ git bisect log</pre> 
<p>If you discover that you made a mistake in specifying the status of a revision, you can save the output of this command to a file, edit it to remove the incorrect entries, and then issue the following commands to return to a corrected state:</p>
 <pre>$ git bisect reset
$ git bisect replay that-file</pre>  <h3>Avoiding testing a commit</h3>
<p>If, in the middle of a bisect session, you know that the suggested revision is not a good one to test (e.g. it fails to build and you know that the failure does not have anything to do with the bug you are chasing), you can manually select a nearby commit and test that one instead.</p>
<p>For example:</p>
 <pre>$ git bisect good/bad                   # previous round was good or bad.
Bisecting: 337 revisions left to test after this (roughly 9 steps)
$ git bisect visualize                  # oops, that is uninteresting.
$ git reset --hard HEAD~3               # try 3 revisions before what
                                        # was suggested</pre> 
<p>Then compile and test the chosen revision, and afterwards mark the revision as good or bad in the usual manner.</p> <h3>Bisect skip</h3>
<p>Instead of choosing a nearby commit by yourself, you can ask Git to do it for you by issuing the command:</p>
 <pre>$ git bisect skip                 # Current version cannot be tested</pre> 
<p>However, if you skip a commit adjacent to the one you are looking for, Git will be unable to tell exactly which of those commits was the first bad one.</p>
<p>You can also skip a range of commits, instead of just one commit, using range notation. For example:</p>
 <pre>$ git bisect skip v2.5..v2.6</pre> 
<p>This tells the bisect process that no commit after <b>v2.5</b>, up to and including <b>v2.6</b>, should be tested.</p>
<p>Note that if you also want to skip the first commit of the range you would issue the command:</p>
 <pre>$ git bisect skip v2.5 v2.5..v2.6</pre> 
<p>This tells the bisect process that the commits between <b>v2.5</b> and <b>v2.6</b> (inclusive) should be skipped.</p> <h3>Bisect next</h3>
<p>Normally, after marking a revision as good or bad, Git automatically computes and checks out the next revision to test. However, if you need to explicitly request the next bisection step, you can use:</p>
 <pre>$ git bisect next</pre> 
<p>You might use this to resume the bisection process after interrupting it by checking out a different revision.</p> <h3>Cutting down bisection by giving more parameters to bisect start</h3>
<p>You can further cut down the number of trials, if you know what part of the tree is involved in the problem you are tracking down, by specifying pathspec parameters when issuing the <b>bisect</b> <b>start</b> command:</p>
 <pre>$ git bisect start -- arch/i386 include/asm-i386</pre> 
<p>If you know beforehand more than one good commit, you can narrow the bisect space down by specifying all of the good commits immediately after the bad commit when issuing the <b>bisect</b> <b>start</b> command:</p>
 <pre>$ git bisect start v2.6.20-rc6 v2.6.20-rc4 v2.6.20-rc1 --
                   # v2.6.20-rc6 is bad
                   # v2.6.20-rc4 and v2.6.20-rc1 are good</pre>  <h3>Bisect run</h3>
<p>If you have a script that can tell if the current source code is good or bad, you can bisect by issuing the command:</p>
 <pre><b>git</b> <b>bisect</b> <b>run</b> <i>&lt;cmd&gt;</i> [<i>&lt;arg&gt;</i>...]</pre> 
<p>Note that <i>&lt;cmd&gt;</i> run with <i>&lt;arg&gt;</i> should exit with code 0 if the current source code is good/old, and exit with a code between 1 and 127 (inclusive), except 125, if the current source code is bad/new.</p>
<p>Any other exit code will abort the bisect process. It should be noted that a program that terminates via <b>exit</b>(<b>-1</b>) leaves <b>$</b>? = 255, (see the <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) manual page), as the value is chopped with &amp; <b>0377</b>.</p>
<p>The special exit code 125 should be used when the current source code cannot be tested. If the script exits with this code, the current revision will be skipped (see <b>git</b> <b>bisect</b> <b>skip</b> above). 125 was chosen as the highest sensible value to use for this purpose, because 126 and 127 are used by POSIX shells to signal specific error status (127 is for command not found, 126 is for command found but not executable—these details do not matter, as they are normal errors in the script, as far as <b>bisect</b> <b>run</b> is concerned).</p>
<p>You may often find that during a bisect session you want to have temporary modifications (e.g. <b>s/</b>#define <b>DEBUG</b> <b>0/</b>#define <b>DEBUG</b> <b>1/</b> in a header file, or &quot;revision that does not have this commit needs this patch applied to work around another problem this bisection is not interested in&quot;) applied to the revision being tested.</p>
<p>To cope with such a situation, after the inner <b>git</b> <b>bisect</b> finds the next revision to test, the script can apply the patch before compiling, run the real test, and afterwards decide if the revision (possibly with the needed patch) passed the test and then rewind the tree to the pristine state. Finally the script should exit with the status of the real test to let the <b>git</b> <b>bisect</b> <b>run</b> command loop determine the eventual outcome of the bisect session.</p> <h2>OPTIONS</h2>
<p><b>--no-checkout</b></p>
<p>Do not checkout the new working tree at each iteration of the bisection process. Instead just update the reference named <b>BISECT_HEAD</b> to make it point to the commit that should be tested.</p><p>This option may be useful when the test you would perform in each step does not require a checked out tree.</p>
<p>If the repository is bare, <b>--no-checkout</b> is assumed.</p> <p><b>--first-parent</b></p>
<p>Follow only the first parent commit upon seeing a merge commit.</p><p>In detecting regressions introduced through the merging of a branch, the merge commit will be identified as introduction of the bug and its ancestors will be ignored.</p>
<p>This option is particularly useful in avoiding false positives when a merged branch contained broken or non-buildable commits, but the merge itself was OK.</p> <h2>EXAMPLES</h2>
<p>•Automatically bisect a broken build between v1.2 and <b>HEAD</b>:</p> <pre>$ git bisect start HEAD v1.2 --      # HEAD is bad, v1.2 is good
$ git bisect run make                # &quot;make&quot; builds the app
$ git bisect reset                   # quit the bisect session</pre>  
<p>•Automatically bisect a test failure between origin and <b>HEAD</b>:</p> <pre>$ git bisect start HEAD origin --    # HEAD is bad, origin is good
$ git bisect run make test           # &quot;make test&quot; builds and tests
$ git bisect reset                   # quit the bisect session</pre>  
<p>•Automatically bisect a broken test case:</p> <pre>$ cat ~/test.sh
#!/bin/sh
make || exit 125                     # this skips broken builds
~/check_test_case.sh                 # does the test case pass?
$ git bisect start HEAD HEAD~10 --   # culprit is among the last 10
$ git bisect run ~/test.sh
$ git bisect reset                   # quit the bisect session</pre> <p>Here we use a <b>test.sh</b> custom script. In this script, if <b>make</b> fails, we skip the current commit. <b>check_test_case.sh</b> should <b>exit</b> <b>0</b> if the test case passes, and <b>exit</b> <b>1</b> otherwise.</p>
<p>It is safer if both <b>test.sh</b> and <b>check_test_case.sh</b> are outside the repository to prevent interactions between the bisect, <b>make</b> and test processes and the scripts.</p> 
<p>•Automatically bisect with temporary modifications (hot-fix):</p> <pre>$ cat ~/test.sh
#!/bin/sh
# tweak the working tree by merging the hot-fix branch
# and then attempt a build
if      git merge --no-commit --no-ff hot-fix &amp;&amp;
        make
then
        # run project specific test and report its status
        ~/check_test_case.sh
        status=$?
else
        # tell the caller this is untestable
        status=125
fi
# undo the tweak to allow clean flipping to the next commit
git reset --hard
# return control
exit $status</pre> <p>This applies modifications from a hot-fix branch before each test run, e.g. in case your build or test environment changed so that older revisions may need a fix which newer ones have already. (Make sure the hot-fix branch is based off a commit which is contained in all revisions which you are bisecting, so that the merge does not pull in too much, or use <b>git</b> <b>cherry-pick</b> instead of <b>git</b> <b>merge</b>.)</p> 
<p>•Automatically bisect a broken test case:</p> <pre>$ git bisect start HEAD HEAD~10 --   # culprit is among the last 10
$ git bisect run sh -c &quot;make || exit 125; ~/check_test_case.sh&quot;
$ git bisect reset                   # quit the bisect session</pre> <p>This shows that you can do without a run script if you write the test on a single line.</p> 
<p>•Locate a good region of the object graph in a damaged repository</p> <pre>$ git bisect start HEAD &lt;known-good-commit&gt; [ &lt;boundary-commit&gt; ... ] --no-checkout
$ git bisect run sh -c '
        GOOD=$(git for-each-ref &quot;--format=%(objectname)&quot; refs/bisect/good-*) &amp;&amp;
        git rev-list --objects BISECT_HEAD --not $GOOD &gt;tmp.$$ &amp;&amp;
        git pack-objects --stdout &gt;/dev/null &lt;tmp.$$
        rc=$?
        rm -f tmp.$$
        test $rc = 0'
$ git bisect reset                   # quit the bisect session</pre> <p>In this case, when <b>git</b> <b>bisect</b> <b>run</b> finishes, <b>bisect/bad</b> will refer to a commit that has at least one parent whose reachable graph is fully traversable in the sense required by <b>git</b> <b>pack-objects</b>.</p> 
<p>•Look for a fix instead of a regression in the code</p> <pre>$ git bisect start
$ git bisect new HEAD    # current commit is marked as new
$ git bisect old HEAD~10 # the tenth commit from now is marked as old</pre> <p>or:</p>
 <pre>$ git bisect start --term-old broken --term-new fixed
$ git bisect fixed
$ git bisect broken HEAD~10</pre>  <h3>Getting help</h3>
<p>Use <b>git</b> <b>bisect</b> to get a short usage description, and <b>git</b> <b>bisect</b> <b>help</b> or <b>git</b> <b>bisect</b> <b>-h</b> to get a long usage description.</p> <h2>SEE ALSO</h2>
<p><b>Fighting regressions with git bisect</b>[1], <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Fighting regressions with git bisect</dd>
</dl>
<p>file:///usr/share/doc/git/html/git-bisect-lk2009.html</p>

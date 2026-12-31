---

title: "svn-bisect(1)"
name: "svn-bisect"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-bisect/"
description: "svn-bisect – Bisect Subversion revisions to find a regression"
---

<p>svn-bisect – Bisect Subversion revisions to find a regression</p> <h2>SYNOPSIS</h2>
<p>svn-bisect start [good_rev [bad_rev]]</p><p>svn-bisect {good|bad} [rev]</p><p>svn-bisect run command</p><p>svn-bisect reset</p><p>svn-bisect status</p><h2>DESCRIPTION</h2>
<p><b>svn-bisect</b> helps to automate finding a bug or behavior change in a <b>Subversion</b> working copy. Given an initial “good” revision, with the desired or original behavior, and a newer “bad” revision, with the undesired or modified behavior, <b>svn-bisect</b> will do a binary search through the revision range to find which revision caused the change.</p>
<p><b>svn-bisect</b> must be initialized in a working copy, with <b>svn-bisect start</b>. It also needs to be given at least one <i>good</i> revision (the baseline) and one <i>bad</i> revision (known modified behavior) revision.</p>
<p>Sub-commands:</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Initializes or reinitializes <b>svn-bisect</b>; optionally takes <i>good</i> and <i>bad</i> revision parameters.</dd> 
<dt><b>good</b><i> rev</i></dt> 
 
<dt><b>bad</b><i> rev</i></dt> 
<dd>Tells <b>svn-bisect</b> that a revision is <i>good</i> or <i>bad</i>, defining or narrowing the search space. If not specified, <i>revision</i> defaults to the current revision in the working copy. <b>svn-bisect</b> will then update to a revision halfway between the new <i>good</i> and <i>bad</i> boundaries. If this update crosses a point where a branch was created, it switches in or out of the branch.</dd> 
<dt><b>reset</b></dt> 
<dd>Resets the working copy to the revision and branch where <b>svn-bisect start</b> was run. In the simple case this is equivalent to <b>rm -r .svn-bisect; svn update</b>, but not if it has crossed branches, and not if you did not start at the <b>HEAD</b> revision. In any case, <b>svn-bisect</b> never keeps track of mixed-revision working copies, so do not use <b>svn-bisect</b> in a working copy that will need to be restored to mixed revisions.</dd> 
<dt><b>status</b></dt> 
<dd>Prints a brief status message.</dd> 
<dt><b>run</b><i> command</i></dt> 
<dd>Runs the bisection in a loop. You must have already defined initial <i>good</i> and <i>bad</i> boundary conditions. Each iteration through the loop runs <i>command</i> as a shell command (a single argument, quoted if necessary) on the chosen revision, then marks the revision as <i>good</i> or <i>bad</i>, based on the exit status of <i>command</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Assume you are trying to find which revision between 1250 and 1400 caused the <b>make check</b> command to fail.</p>
<p> <br/> svn-bisect start 1250 1400 <br/> svn-bisect run 'make check' <br/> svn-bisect reset</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SVN</dt> 
<dd>The Subversion command-line program to call (default <b>svn</b>).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>.svn-bisect</dt> 
<dd>The directory containing state information, removed after a successful bisection.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-bisect/">git-bisect</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Written by Robert Millan and Peter Samuelson, for the Debian Project (but may be used by others).</p>

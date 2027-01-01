---
title: "atSetVersAlias(3)"
name: "atsetversalias"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atsetversalias/"
description: "atSetVersAlias, atDelVersAlias, atVno, atGen, atRev – version handling"
---

<p>atSetVersAlias, atDelVersAlias, atVno, atGen, atRev – version handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
int atSetVersAlias (Af_key *aso; char *aliasName);
int atDelVersAlias (Af_key *aso; char *aliasName);
int atVno (Af_key *aso);
void atGen (int versionNumber)
void atRev (int versionNumber)</code></pre><h2>DESCRIPTION</h2>
<p><i>atSetVersAlias</i> sets a version number alias (a unique symbolic name for a version) for <i>aso</i>. The function checks, whether <i>aliasName</i> is unique within the ASOs history and complains, if not. It returns TRUE on success and FALSE otherwise. The case that the version already had the alias name is considered as success.</p>
<p><i>atDelVersAlias</i> deletes the given <i>aliasName</i> from the list of version aliases attached to <i>aso</i>. It returns TRUE on success and FALSE otherwise. It also returns TRUE, when the alias name did not exist.</p>
<p><i>atVno</i> returns a compact representation of <i>aso</i>s generation and revision number, packed into a single integer. <i>atGen</i> extracts the generation number, and <i>atRev</i> the revision number from a <i>versionNumber</i> in compact representation.</p> <h2>DIAGNOSTICS</h2>
<p>On error, the <i>atError</i> variable is set to an appropriate error code, and <i>atErrMsg</i> holds a diagnostic message.</p>

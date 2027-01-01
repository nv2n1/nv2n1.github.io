---
title: "atSetComment(3)"
name: "atsetcomment"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atsetcomment/"
description: "atSetComment, atUnlock – log and lock handling"
---

<p>atSetComment, atUnlock – log and lock handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
int atSetComment (Af_key *aso, int commentType, char *commentText, int mode);
int atUnlock (Af_key *aso);</code></pre><h2>DESCRIPTION</h2>
<p><i>atSetComment</i> sets a comment attribute for the attributed software object <i>aso</i>. Valid <i>commentType</i>s are</p>
<dl> 
<dt>AT_COMMENT_INTENT</dt> 
<dd>for expressing a change intent describing planned modifications.</dd> 
<dt>AT_COMMENT_DESCR</dt> 
<dd>for issuing a descriptive text expressing the purpose of the document.</dd> 
<dt>AT_COMMENT_LOG</dt> 
<dd>for writing a change log describing the changes made.</dd>
</dl>
<p>With the argument <i>commentText</i>, a default text may be given. According to the mode (see below), the user will be asked for entering the comment attribute value. When a default text is given, this will be offered for modification. With an commentText argument, the previous of the according comment attribute is taken as default text.</p>
<p>With the <i>mode</i> field, the behavior of atSetComment can be influenced. Three flags may me set:</p>
<dl> 
<dt>AT_FROMSTDIN</dt> 
<dd>advises atSetComment to read the user input from standard input, otherwise an editor will be started.</dd> 
<dt>AT_REUSE</dt> 
<dd>causes reuse of the comment text expressed during the previous invocation of atSetComment, if there was any.</dd> 
<dt>AT_CONFIRM</dt> 
<dd>lets the user confirm, that an comment shall be expressed. Otherwise, atSetComment asks for the comment text without prior confirmation. This flag is ignored, when AT_FROMSTDIN is set and the change comment is taken from standard input.</dd>
</dl>
<p><i>atUnlock</i> unlocks <i>aso</i> by calling af_unlock (manual page af_lock(3)). If a change intent was previously set for <i>aso</i>, this will be eliminated.</p> <h2>DIAGNOSTICS</h2>
<p>atSetComment and atUnlock return FALSE (zero) on error. Additionally, the <i>atError</i> variable is set and <i>afErrMsg</i> holds a diagnostic message.</p> <h2>ENVIRONMENT</h2>
<p>EDITOR - the default editor to be called.</p> <h2>SEE ALSO</h2>
<p>af_lock(3)</p>

---
title: "atBindDisplayErrors(3)"
name: "atbinddisplayerrors"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atbinddisplayerrors/"
description: "atBindAddRule, atBindDelRule, atBindRuleFile, atBindDisplayErrors, atBindTestRule, atBindShowRules, atBindListRules – version bind rule handling"
---

<p>atBindAddRule, atBindDelRule, atBindRuleFile, atBindDisplayErrors, atBindTestRule, atBindShowRules, atBindListRules – version bind rule handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
int atBindAddRule (char *ruleName, char *ruleBody, char *srcFile, int srcLine);
int atBindDelRule (char *ruleName);
int atBindRuleFile (char *fileName);
int atBindDisplayErrors;
int atBindTestRule (char *ruleName);
int atBindShowRules (void);
char** atBindListRules (void);</code></pre><h2>DESCRIPTION</h2>
<p>The atBind module maintains an internal database storing all known version bind rules.</p>
<p>The <i>atBindAddRule</i> function stores a new rule in the internal database. It expects the rule name, optionally including parameter definitions, and the rule body as string arguments. Additionally, the filename (<i>srcFile</i>) of the file, where the rule is read from, and the line within that file (<i>srcLine</i>), may be given. This is used for producing proper error messages. atBindAddRule returns -1 on error, 0 otherwise.</p>
<p><i>atBindDelRule</i> removes a previously defined rule from the internal database. It returns a negative return value (-1), when no rule with the given name was not found in the internal database.</p>
<p>The <i>atBindRuleFile</i> function scans a file containing version bind rules and adds all contained rules to the internal database. It returns the number of version bind rules successfully added to the internal database. A zero return value may also indicate an error.</p>
<p>The switch <i>atBindDisplayErrors</i> may be set TRUE to enable error reporting during parsing of version binding rules. Error messages will be written directly to standard error. Initially, atBindDisplayErrors is set FALSE.</p>
<p><i>AtBindTestRule</i> reports whether <i>ruleName</i> is defined as version binding rule or not. It returns a non zero (TRUE) value when the name is defined, otherwise FALSE.</p>
<p><i>atBindShowRules</i> dumps the internal database to the standard output. Return value is always TRUE.</p>
<p><i>atBindListRules</i> returns all known bind rule names in a list. The list memory is allocated by use of <a href="/docs/linux/man/3-malloc/">malloc</a>(3). On error, atBindListRules returns a null pointer.</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, each routine returns a null value, the variable <i>atBindError</i> is set true (non-zero), and an explaining message is copied to the <i>atBindErrorMsg</i> string buffer. The atBindError variable is cleared upon successful calls, the message buffer remains unchanged.</p> <h2>ENVIRONMENT</h2>
<p><i>SHAPETOOLS</i> - list of path names as search space for files containing version bind rules. The bind rule files must be named <i>BindRules</i>. Default path is <i>/usr/local/lib/shape</i>.</p> <h2>FILES</h2>
<p>$SHAPETOOLS/BindRules</p> <h2>SEE ALSO</h2>
<p>atbind(3)</p>

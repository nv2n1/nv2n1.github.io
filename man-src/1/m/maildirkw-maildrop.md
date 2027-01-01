---
title: "maildirkw.maildrop(1)"
name: "maildirkw-maildrop"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maildirkw-maildrop/"
description: "maildirkw – set maildir message keywords"
---

<p>maildirkw – set maildir message keywords</p> <h2>SYNOPSIS</h2>
<p>maildirkw [-l] [-a] [-r] {maildir} {message} [keyword...]</p><p>maildirkw {-L} {maildir}</p><h2>DESCRIPTION</h2>
<p><b>maildirkw</b> modifies the Courier IMAP server compatible maildir message keywords. This command allows an easy way to set or clear custom IMAP keywords associated with a particular message. <i>maildir</i> is the pathname to a maildir, or a maildir folder. The <b>-L</b> option lists all messages in the maildir, and their associated keywords. <i>message</i> specified which message's keywords should be set. One or more <i>keyword</i>s specifies a list of keywords to be set for this message. The specified list of <i>keyword</i>s replaces any keywords presently set for the <i>message</i>, unless the <b>-a</b> or the <b>-r</b> option is specified.</p>
<p>The <b>-a</b> option adds the <i>keyword</i> to existing keywords that are set for <i>message</i>. The <b>-r</b> removes <i>keyword</i>s from <i>message</i>, leaving any remaining keywords set in place.</p>
<p>The <b>-l</b> should be used if the Courier IMAP server's configuration file has the IMAP_USELOCKS option set. <b>-l</b> enables a compatible locking mechanism to update the message's keywords.</p> <h2>SEE ALSO</h2>
<p><b></b><b>maildiracl</b>(1)[1], <b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[2].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>maildiracl</b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildiracl.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildirmake.html</p>

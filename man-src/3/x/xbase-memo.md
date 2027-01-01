---
title: "XBase::Memo(3)"
name: "xbase-memo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xbase-memo/"
description: "XBase::Memo – Generic support for various memo formats"
---

<p>XBase::Memo – Generic support for various memo formats</p> <h2>SYNOPSIS</h2>
<p>Used indirectly, via XBase. Users should check its man page.</p><h2>DESCRIPTION</h2>
<p>Objects of this class are created to deal with memo files, currently .dbt, .fpt and .smt (code for this provided by Dirk Tostmann). Package XBase::Memo defines methods <b>read_header</b> to parse that header of the file and set object's structures, <b>write_record</b> and <b>last_record</b> to write the records properly formatted and find the end of file.</p>
<p>There are four separate subpackages in XBase::Memo, dBaseIII, dBaseIV, Fox and Apollo. Memo objects are effectively of one of these types and they override their specific record handling routines where appropriate.</p> <h2>VERSION</h2>
<p>1.02</p> <h2>AVAILABLE FROM</h2>
<p>http://www.adelton.com/perl/DBD-XBase/</p> <h2>AUTHOR</h2>
<p>(c) 1997--2011 Jan Pazdziora.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XBase</b>(3)</p>

---
title: "DBM::Deep::Iterator(3)"
name: "dbm-deep-iterator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-iterator/"
description: "DBM::Deep::Iterator – iterator for FIRSTKEY() and NEXTKEY()"
---

<p>DBM::Deep::Iterator – iterator for FIRSTKEY() and NEXTKEY()</p> <h2>PURPOSE</h2>
<p>This is an internal-use-only object for DBM::Deep. It is the iterator for <b>FIRSTKEY()</b> and <b>NEXTKEY()</b>.</p> <h2>OVERVIEW</h2>
<p>This object</p> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>The constructor takes a hashref of params. The hashref is assumed to have the following elements:</p>
<ul> <li>engine (of type DBM::Deep::Engine</li> <li>base_offset (the base_offset of the invoking DBM::Deep object)</li>
</ul> <h3><b>reset()</b></h3>
<p>This method takes no arguments.</p>
<p>It will reset the iterator so that it will start from the beginning again.</p>
<p>This method returns nothing.</p> <h3>get_next_key( $obj )</h3>

---
title: "DBM::Deep::Iterator::File::BucketList(3)"
name: "dbm-deep-iterator-file-bucketlist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-iterator-file-bucketlist/"
description: "DBM::Deep::Iterator::BucketList – mediate between DBM::Deep::Iterator and DBM::Deep::Engine::Sector::BucketList"
---

<p>DBM::Deep::Iterator::BucketList – mediate between DBM::Deep::Iterator and DBM::Deep::Engine::Sector::BucketList</p> <h2>PURPOSE</h2>
<p>This is an internal-use-only object for DBM::Deep. It acts as the mediator between the DBM::Deep::Iterator object and a DBM::Deep::Engine::Sector::BucketList sector.</p> <h2>OVERVIEW</h2>
<p>This object, despite the implied class hierarchy, does <b>NOT</b> inherit from DBM::Deep::Iterator. Instead, it delegates to it, essentially acting as a facade over it. &quot;get_next_key&quot; in DBM::Deep::Iterator will instantiate one of these objects as needed to handle an BucketList sector.</p> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>The constructor takes a hashref of params and blesses it into the invoking class. The hashref is assumed to have the following elements:</p>
<ul> <li>iterator (of type DBM::Deep::Iterator</li> <li>sector (of type DBM::Deep::Engine::Sector::BucketList</li>
</ul> <h3><b>at_end()</b></h3>
<p>This takes no arguments.</p>
<p>This returns true/false indicating whether this sector has any more elements that can be iterated over.</p> <h3><b>get_next_iterator()</b></h3>
<p>This takes no arguments.</p>
<p>This returns the next key pointed to by this bucketlist. This value is suitable for returning by FIRSTKEY or <b>NEXTKEY()</b>.</p>
<p>If the bucketlist is exhausted, it returns nothing.</p>

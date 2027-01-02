---
title: "DBM::Deep::Null(3)"
name: "dbm-deep-null"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-null/"
description: "DBM::Deep::Null – NULL object"
---

<p>DBM::Deep::Null – NULL object</p> <h2>PURPOSE</h2>
<p>This is an internal-use-only object for DBM::Deep. It acts as a NULL object in the same vein as MARCEL's Class::Null. I couldn't use Class::Null because DBM::Deep needed an object that always evaluated as undef, not an implementation of the Null Class pattern.</p> <h2>OVERVIEW</h2>
<p>It is used to represent null sectors in DBM::Deep.</p>

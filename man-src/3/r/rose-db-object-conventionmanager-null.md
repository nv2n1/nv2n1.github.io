---
title: "Rose::DB::Object::ConventionManager::Null(3)"
name: "rose-db-object-conventionmanager-null"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-conventionmanager-null/"
description: "Rose::DB::Object::ConventionManager::Null – A singleton convention manager that does nothing."
---

<p>Rose::DB::Object::ConventionManager::Null – A singleton convention manager that does nothing.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Product;
  use Rose::DB::Object;
  our @ISA = qw(Rose::DB::Object);
  # This really sets the convention manager to a
  # Rose::DB::Object::ConventionManager::Null object
  __PACKAGE__-&gt;meta-&gt;convention_manager(undef);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::ConventionManager::Null is a subclass of Rose::DB::Object::ConventionManager that does nothing. That is, it overrides every method with no-ops that always return undef or an empty list, depending on calling context. This class is a singleton.</p>
<p>When a piece of metadata is missing, the convention manager is asked to provide it. This &quot;null&quot; convention manager class is useful if you do not want the convention manager to provide any information. In other words, use this convention manager class if you want to force all metadata to be explicitly specified.</p>
<p>See the Rose::DB::Object::ConventionManager documentation for more information on convention managers.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

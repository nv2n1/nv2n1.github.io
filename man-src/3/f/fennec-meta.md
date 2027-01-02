---
title: "Fennec::Meta(3)"
name: "fennec-meta"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fennec-meta/"
description: "Fennec::Meta – The meta-object added to all Fennec test classes."
---

<p>Fennec::Meta – The meta-object added to all Fennec test classes.</p> <h2>DESCRIPTION</h2>
<p>When you &quot;use Fennec;&quot; a function is added to you class named 'FENNEC' that returns the single Fennec meta-object that tracks information about your class.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>parallel</dt> 
<dd>Maximum number of parallel tests that can be run for your class.</dd> 
<dt>class</dt> 
<dd>Name of your class.</dd> 
<dt>fennec</dt> 
<dd>Name of the class that was used to load fennec (usually 'Fennec')</dd> 
<dt>base</dt> 
<dd>Base class Fennec put in place, if any.</dd> 
<dt>test_sort</dt> 
<dd>What method of test sorting was specified, if any.</dd> 
<dt>with_tests</dt> 
<dd>List of test templates loaded into your class.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Fennec is free software; Standard perl license.</p>
<p>Fennec is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>

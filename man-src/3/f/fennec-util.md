---
title: "Fennec::Util(3)"
name: "fennec-util"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fennec-util/"
description: "Fennec::Util – Utility functions"
---

<p>Fennec::Util – Utility functions</p> <h2>DESCRIPTION</h2>
<p>This class provides useful utility functions used all over Fennec.</p> <h2>EXPORTS</h2>
<dl> 
<dt>require_module( 'Some::Module' )</dt> 
<dd>Can be used to load modules stored in strings.</dd> 
<dt>inject_sub( $package, $name, $code )</dt> 
<dd>Inject a sub into a package.</dd> 
<dt>accessors( @attributes )</dt> 
<dd>Generate basic accessors for the given attributes into the calling package.</dd> 
<dt>@call = <b>get_test_call()</b></dt> 
<dd>Look back through the stack and find the last call that took place in a test class.</dd>
</dl> <h2>API STABILITY</h2>
<p>Fennec versions below 1.000 were considered experimental, and the API was subject to change. As of version 1.0 the API is considered stabilized. New versions may add functionality, but not remove or significantly alter existing functionality.</p> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Fennec is free software; Standard perl license.</p>
<p>Fennec is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>

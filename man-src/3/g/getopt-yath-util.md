---
title: "Getopt::Yath::Util(3)"
name: "getopt-yath-util"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-util/"
description: "Getopt::Yath::Util – Utility functions for Getopt::Yath"
---

<p>Getopt::Yath::Util – Utility functions for Getopt::Yath</p> <h2>DESCRIPTION</h2>
<p>Collection of utility functions for Getopt::Yath.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Yath::Util qw{
        fqmod
        mod2file
        decode_json
        encode_json
        encode_json_file
        decode_json_file
    };</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$module = fqmod($name, $prefix)</dt> 
 
<dt>$module = fqmod($name, $prefix, no_require =&gt; $BOOL)</dt> 
 
<dt>$module = fqmod($name, \@prefixes)</dt> 
 
<dt>$module = fqmod($name, \@prefixes, no_require =&gt; $BOOL)</dt> 
<dd>Look for a module named &quot;${prefix}::${name}&quot; for each provided prefix. Will returns the first one it finds that can be loaded. If &quot;no_require =&gt; 1&quot; is provided it will not attempt to load any and will usually just return using the first prefix. <p>If $name starts with a '+' then it is assumed to already be a fully qualified module name and the module name will be returned with the '+' removed.</p> <p>If $name starts with one of the prefixes, no prefix will be added and the original $name will be returned.</p> <p>This function will throw an exception if it cannot find a valid module.</p> </dd> 
<dt>$file = mod2file($module)</dt> 
<dd>Convert a module name to a filename.</dd> 
<dt>$data = decode_json($json)</dt> 
<dd>Decode a json string to perl data.</dd> 
<dt>$json = encode_json($data)</dt> 
<dd>Encode perl data into a json string using only ascii characters.</dd> 
<dt>$file = encode_json_file($data)</dt> 
<dd>Encode the data to a json file. A new tempfile filename is returned.</dd> 
<dt>$data = decode_json_file($path)</dt> 
<dd>Decode json from specified filename.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>

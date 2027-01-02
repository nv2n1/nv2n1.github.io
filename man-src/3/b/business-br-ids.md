---
title: "Business::BR::Ids(3)"
name: "business-br-ids"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-ids/"
description: "Business::BR::Ids – Modules for dealing with Brazilian identification codes (CPF, CNPJ, ...)"
---

<p>Business::BR::Ids – Modules for dealing with Brazilian identification codes (CPF, CNPJ, ...)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::Ids;
  my $cpf = '390.533.447-05';
  print "ok as CPF" if test_id('cpf', $cpf);
  my $cnpj = '90.117.749/7654-80';
  print "ok as CNPJ" if test_id('cnpj', $cnpj);</code></pre><h2>DESCRIPTION</h2>
<p>This is a generic module for handling the various supported operations on Brazilian identification numbers and codes. For example, it is capable to test the correctness of CPF, CNPJ and IE numbers without the need for explicitly 'requiring' or 'using' this modules (doing it automatically on demand).</p>
<dl> 
<dt><b>test_id</b></dt> 
<dd> <pre>  test_id($entity_type, @args); 
  test_id('cpf', $cpf); # the same as &quot;require Business::BR::CPF; Business::BR::CPF::test_cpf($cpf)&quot;
    </pre> <p>Tests for correct inputs of ids which have a corresponding Business::BR module. For now, the supported id types are 'cpf', 'cnpj', 'ie', and 'pis'.</p> </dd> 
<dt><b>canon_id</b></dt> 
<dd> <pre>  canon_id($entity_type, @args)
    </pre> <p>Transform the input to a canonical form. The canonical form is well-defined and as short as possible. For instance, &quot;canon_id('cpf', '29.128.129-11')&quot; returns '02912812911' which has exactly 11 digits and no extra character.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>&quot;test_id&quot; is exported by default. &quot;canon_id&quot;, &quot;format_id&quot;, &quot;parse_id&quot; and &quot;random_id&quot; are exported on demand.</p> <h2>SEE ALSO</h2>
<p>Details on handling CPF, CNPJ, IE and PIS can be found in the specific modules:</p>
<ul> <li>Business::BR::CPF</li> <li>Business::BR::CNPJ</li> <li>Business::BR::IE</li> <li>Business::BR::PIS</li>
</ul>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Business-BR-Ids</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2007 by A. R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

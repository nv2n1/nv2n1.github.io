---
title: "Business::BR::CPF(3)"
name: "business-br-cpf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-cpf/"
description: "Business::BR::CPF – Perl module to test for correct CPF numbers"
---

<p>Business::BR::CPF – Perl module to test for correct CPF numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::CPF; 
  print "ok " if test_cpf('390.533.447-05'); # prints 'ok '
  print "bad " unless test_cpf('231.002.999-00'); # prints 'bad '</code></pre><h2>DESCRIPTION</h2>
<p>The CPF number is an identification number of Brazilian citizens emitted by the Brazilian Ministry of Revenue, which is called &quot;Ministério da Fazenda&quot;.</p>
<p>CPF stands for &quot;Cadastro de Pessoa Física&quot; (literally, physical person registration) as opposed to the CNPJ number for companies.</p>
<p>The CPF is comprised of a base of 9 digits and 2 check digits. It is usually written like '231.002.999-00' so as to be more human-readable.</p>
<p>This module provides &quot;test_cpf&quot; for checking that a CPF number is <i>correct</i>. Here a <i>correct CPF number</i> means</p>
<ul> <li>it is 11 digits long</li> <li>it satisfies the two check equations mentioned below</li>
</ul>
<p>Before checking, any non-digit letter is stripped, making it easy to test formatted entries like '231.002.999-00' and entries with extra blanks like ' 999.221.222-00 '.</p>
<dl> 
<dt><b>test_cpf</b></dt> 
<dd> <pre>  test_cpf('999.444.333-55') # incorrect CPF, returns 0
  test_cpf(' 263.946.533-30 ') # is ok, returns 1
  test_cpf('888') # nope, returns undef
    </pre> <p>Tests whether a CPF number is correct. Before testing, any non-digit character is stripped. Then it is expected to be 11 digits long and to satisfy two check equations which validate the last two check digits. See &quot;THE CHECK EQUATIONS&quot;.</p> <p>The policy to get rid of '.' and '-' is very liberal. It indeeds discards anything that is not a digit (0, 1, ..., 9) or letter. That is handy for discarding spaces as well</p>  <pre>  test_cpf(' 263.946.533-30 ') # is ok, returns 1
    </pre> <p>But extraneous inputs like '#333%444*2.3+2-00' are also accepted. If you are worried about this kind of input, just check against a regex:</p>  <pre>  warn &quot;bad CPF: only digits (11) expected&quot; 
    unless ($cpf =~ /^\d{11}$/);
  warn &quot;bad CPF: does not match mask '___.___.___-__'&quot; 
    unless ($cpf =~ /^\d{3}\.\d{3}\.\d{3}-\d{2}$/);
    </pre> <p>NOTE. Integer numbers like 9999811299 (or 99_998_112_99) with fewer than 11 digits will be normalized (eg. to &quot;09999811299&quot;) before testing.</p> </dd> 
<dt><b>canon_cpf</b></dt> 
<dd> <pre>  canon_cpf(99); # returns '00000000099'
  canon_cpf('999.999.999-99'); # returns '99999999999'
    </pre> <p>Brings a candidate for a CPF number to a canonical form. In case, the argument is an integer, it is formatted to at least eleven digits. Otherwise, it is stripped of any non-alphanumeric characters and returned as it is.</p> </dd> 
<dt><b>format_cpf</b></dt> 
<dd> <pre>  format_cpf('00000000000'); # returns '000.000.000-00'
    </pre> <p>Formats its input into '000.000.000-00' mask. First, the argument is canon'ed and then dots and hyphen are added to the first 11 digits of the result.</p> </dd> 
<dt><b>parse_cpf</b></dt> 
<dd> <pre>  ($base, $dv) = parse_cpf($cpf);
  $hashref = parse_cpf('999.222.111-00'); # { base =&gt; '999222111', dv =&gt; '00' }
    </pre> <p>Splits a candidate for CPF number into base and check digits (dv - dígitos de verificação). It canon's the argument before splitting it into 9- and 2-digits parts. In a list context, returns a two-element list with the base and the check digits. In a scalar context, returns a hash ref with keys 'base' and 'dv' and associated values.</p> </dd> 
<dt><b>random_cpf</b></dt> 
<dd> <pre>  $rand_cpf = random_cpf($valid);
  $correct_cpf = random_cpf();
  $cpf = random_cpf(1); # also a correct CPF
  $bad_cpf = random_cpf(0); # an incorrect CPF
    </pre> <p>Generates a random CPF. If $valid is omitted or 1, it is guaranteed to be <i>correct</i>. If $valid is 0, it is guaranteed to be <i>incorrect</i>. This function is intented for mass test. (Use it wisely.)</p> <p>The implementation is simple: just generate a 9-digits random number, hopefully with a uniform distribution and then compute the check digits. If $valid==0, the check digits are computed <b>not to</b> satisfy the check equations.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>&quot;test_cpf&quot; is exported by default. &quot;canon_cpf&quot;, &quot;format_cpf&quot;, &quot;parse_cpf&quot; and &quot;random_cpf&quot; can be exported on demand.</p> <h2>THE CHECK EQUATIONS</h2>
<p>A correct CPF number has two check digits which are computed from the base 9 first digits. Consider the CPF number written as 11 digits</p>

<pre>  c[1] c[2] c[3] c[4] c[5] c[6] c[7] c[8] c[9] dv[1] dv[2]
</pre>
<p>To check whether a CPF is correct or not, it has to satisfy the check equations:</p>

<pre>  c[1]*10+c[2]*9+c[3]*8+c[4]*7+c[5]*6+
          c[6]*5+c[7]*4+c[8]*3+c[9]*2+dv[1] = 0 (mod 11) or
                                            = 1 (mod 11) (if dv[1]=0)
</pre>
<p>and</p>

<pre>  c[2]*10+c[3]*9+c[4]*8+c[5]*7+c[6]*6+
          c[7]*5+c[8]*4+c[9]*3+dv[1]*2+dv[2] = 0 (mod 11) or
                                             = 1 (mod 11) (if dv[2]=0)
</pre> <h2>BUGS</h2>
<p>I heard that there are exceptions of CPF numbers which don't obey the check equations and are still authentic. I have never found one of them.</p> <h2>SEE ALSO</h2>
<p>To make sure this module works, one can try the results obtained against those found with &quot;Comprovante de Inscrição e de Situação Cadastral no CPF&quot;, a web page which the Brazilian Ministry of Revenue provides for public consultation on regularity status of the taxpayer. This page tells if the CPF number is a correct entry (11-digits-long with verified check digits), if it references a real person and if he/she is regular with the government body.</p>
<p>Given a bad CPF, the after-submit page tells &quot;CPF incorreto&quot;. If the CPF is a good one but does not reference a real person, it says &quot;CPF não existe em nossa base de dados&quot; (CPF does not exist in our database). Otherwise, it shows a details form for the identified taxpayer.</p>
<p>Note that this module only tests correctness. It doesn't enter the merit whether the CPF number actually exists at the Brazilian government databases.</p>
<p>As you might have guessed, this is not the first Perl module to approach this kind of functionality. Take a look at</p>

<pre>  http://search.cpan.org/search?module=Brasil::Checar::CPF
  http://search.cpan.org/search?query=cpf&amp;mode=all
</pre>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Business-BR-Ids By doing so, the author will receive your reports and patches, as well as the problem and solutions will be documented.</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by A. R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 112:</dt> 
<dd>Non-ASCII character seen before =encoding in '&quot;Ministério'. Assuming CP1252</dd>
</dl>

---
title: "Business::BR::CNPJ(3)"
name: "business-br-cnpj"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-cnpj/"
description: "Business::BR::CNPJ – Perl module to test for correct CNPJ numbers"
---

<p>Business::BR::CNPJ – Perl module to test for correct CNPJ numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::CNPJ; 
  print "ok " if test_cnpj('90.117.749/7654-80'); # prints 'ok '
  print "bad " unless test_cnpj('88.222.111/0001-10'); # prints 'bad '</code></pre><h2>DESCRIPTION</h2>
<p>The CNPJ number is an identification number of Brazilian companies emitted by the Brazilian Ministry of Revenue, which is called &quot;Ministério da Fazenda&quot;.</p>
<p>CNPJ stands for &quot;Cadastro Nacional de Pessoa Jurídica&quot; (literally, national juridical person registration) as opposed to the CPF number for natural persons. Sometime ago, it was called CGC (&quot;Cadastro Geral de Contribuinte&quot; or general taxpayer registration).</p>
<p>The CNPJ is comprised of a base of 8 digits, a 4-digits radical and 2 check digits. It is usually written like '11.111.111/0001-55' so as to be more human-readable.</p>
<p>This module provides &quot;test_cnpj&quot; for checking that a CNPJ number is <i>correct</i>. Here a <i>correct CNPJ number</i> means</p>
<ul> <li>it is 14 digits long</li> <li>it satisfies the two check equations mentioned below</li>
</ul>
<p>Before checking, any non-digit letter is stripped, making it easy to test formatted entries like '11.111.111/0001-55' and entries with extra blanks like ' 43.337.004 / 0001-72 '.</p>
<dl> 
<dt><b>test_cnpj</b></dt> 
<dd> <pre>  test_cnpj('48.999.764/0001-60') # incorrect CPF, returns 0
  test_cnpj(' 43.337.004/0001-72 ') # is ok, returns 1
  test_cnpj('888') # nope, returns undef
    </pre> <p>Tests whether a CNPJ number is correct. Before testing, any non-digit character is stripped. Then it is expected to be 14 digits long and to satisfy two check equations which validate the last two check digits. See &quot;THE CHECK EQUATIONS&quot;.</p> <p>The policy to get rid of '.', '/' and '-' is very liberal. It indeeds discards anything that is not a digit (0, 1, ..., 9) or letter. That is handy for discarding spaces as well.</p>  <pre>  test_cnpj(' 66.818.021/0001-27 ') # is ok, returns 1
    </pre> <p>But extraneous inputs like 'a53##045%4-20**0001!50' are also accepted. If you are worried about this kind of input, just check against a regex:</p>  <pre>  warn &quot;bad CNPJ: only digits (14) expected&quot; 
    unless ($cnpj =~ /^\d{14}$/);
  warn &quot;bad CNPJ: does not match mask '__.___.___/____-__'&quot; 
    unless ($cnpj =~ /^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$/);
    </pre> <p>NOTE. Integer numbers like 3337004000158 (or 3_337_004_0001_58) with fewer than 14 digits will be normalized (eg. to 03_337_004_0001_58) before testing.</p> </dd> 
<dt><b>canon_cnpj</b></dt> 
<dd> <pre>  canon_cnpj(1); # returns '00000000000001'
  canon_cnpj('99.999.222/0001-12'); # returns '99999222000112'
    </pre> <p>Canon's a candidate for a CNPJ number. In case, the argument is an integer, it is formatted to at least fourteen digits. Otherwise, it is stripped of any non-alphanumeric characters and returned as it is.</p> </dd> 
<dt><b>format_cnpj</b></dt> 
<dd> <pre>  format_cnpj('00 000 000 0000 00'); # returns '00.000.000/0000-00'
    </pre> <p>Formats its input into '00.000.000/0000-00' mask. First, the argument is canon'ed and then dots, slash and hyphen are added to the first 14 digits of the result.</p> </dd> 
<dt><b>parse_cnpj</b></dt> 
<dd> <pre>  ($base, $filial, $dv) = parse_cnpj($cpf);
  $hashref = parse_cnpj('11.222.333/4444-00'); # { base =&gt; '11222333', filial =&gt; '4444' dv =&gt; '00' }
    </pre> <p>Splits a candidate for CNPJ number into base, radical and check digits (dv - dígitos de verificação). It canon's the argument before splitting it into 8-, 4- and 2-digits parts. In a list context, returns a three-element list with the base, the radical and the check digits. In a scalar context, returns a hash ref with keys 'base', 'filial' and 'dv' and associated values.</p> </dd> 
<dt><b>random_cnpj</b></dt> 
<dd> <pre>  $rand_cnpj = random_cnpj($valid);
  $good_cnpj = random_cnpj();
  $cnpj = random_cnpj(1); # also a good one
  $bad_cnpj = random_cnpj(0); # bad CNPJ
    </pre> <p>Generates a random CNPJ. If $valid is omitted or 1, it is guaranteed to be <i>correct</i>. If $valid is 0, it is guaranteed to be <i>incorrect</i>. This function is intented for mass test. (Use it wisely.)</p> <p>The implementation is: generate a 8-digits random number for the base, and the variation is chosen 95% of the time to be '0001' and the other 5% a skewed random distribution with the expression &quot;int(sqr rand(1E8))&quot; is used. A uniform distribution is expected from &quot;rand&quot;. With the base and variation, the check digits are computed. If $valid==0, the check digits are computed <b>not to</b> satisfy the check equations.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>&quot;test_cnpj&quot; is exported by default. &quot;canon_cnpj&quot;, &quot;format_cnpj&quot;, &quot;parse_cnpj&quot; and &quot;random_cnpj&quot; can be exported on demand.</p> <h2>THE CHECK EQUATIONS</h2>
<p>A correct CNPJ number has two check digits which are computed from the 12 first digits. Consider the CNPJ number written as 14 digits</p>

<pre>  c[1] c[2] c[3] c[4] c[5] c[6] c[7] c[8] c[9] c[10] c[11] c[12] dv[1] dv[2]
</pre>
<p>To check whether a CNPJ is correct or not, it has to satisfy the check equations:</p>

<pre>  5*c[1]+4*c[2]+3*c[3]+2*c[4]+9*c[5]+
  8*c[6]+7*c[7]+6*c[8]+5*c[9]+4*c[10]+
                      3*c[11]+2*c[12]+dv[1] = 0 (mod 11) or
                                            = 1 (mod 11) (if dv[1]=0)
</pre>
<p>and</p>

<pre>  6*c[1]+5*c[2]+4*c[3]+3*c[4]+2*c[5]+
  9*c[6]+8*c[7]+7*c[8]+6*c[9]+5*c[10]+
              4*c[11]+3*c[12]+2*dv[1]+dv[2] = 0 (mod 11) or
                                            = 1 (mod 11) (if dv[2]=0)
</pre> <h2>BUGS</h2>
<p>I heard that there are exceptions of CNPJ numbers which don't obey the check equations and are still authentic. I have never found one of them.</p> <h2>SEE ALSO</h2>
<p>To make sure this module works, one can try the results obtained against those found with &quot;Emissão de Comprovante de Inscrição e de Situação Cadastral de Pessoa Jurídica&quot;, a web page which the Brazilian Ministry of Revenue provides for public consultation on regularity status of the taxpayer. This page tells if the CNPJ number is a correct entry (14-digits-long with verified check digits), if it references a real company and if it is regular with the government body.</p>
<p>Given a bad CNPJ, the after-submit page tells &quot;O número do CNPJ não é válido&quot; (the CNPJ number is not valid). If the CNPJ is a good one but does not reference a real company, it says &quot;CNPJ não existe em nossa base de dados&quot; (CNPJ does not exist in our database). Otherwise, it shows a details form for the identified taxpayer.</p>
<p>Note that this module only tests correctness. It doesn't enter the merit whether the CNPJ number actually exists at the Brazilian government databases.</p>
<p>As you might have guessed, this is not the first Perl module to approach this kind of functionality. Take a look at</p>

<pre>  http://search.cpan.org/search?module=Brasil::Checar::CGC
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

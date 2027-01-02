---
title: "Business::BR::IE(3)"
name: "business-br-ie"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-br-ie/"
description: "Business::BR::IE – Perl module to test for correct IE numbers"
---

<p>Business::BR::IE – Perl module to test for correct IE numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::BR::IE qw(test_ie canon_ie format_ie random_ie); 
  test_ie('sp', '110.042.490.114') # 1
  test_ie('pr', '123.45678-50') # 1
  test_ie('ac', '01.004.823/001-12') # 1
  test_ie('al', '24.000.004-8') # 1
  test_ie('am', '04.117.161-6') # 1
  test_ie('ba', '123456-63') # 1
  test_ie('ma', '12.000.038-5') # 1
  test_ie('mg', '062.307.904/0081') #1
  test_ie('rr', '24.006.628-1') # 1
  test_ie('ap', '03.012.345-9') # 1</code></pre><h2>DESCRIPTION</h2>
<p>YET TO COME. Handles IE for the states of Acre (AC), Alagoas (AL), Amapá (AP), Amazonas (AM), Bahia (BA), Maranhão (MA), Minas Gerais (MG), Paraná (PR), Rondônia (RO), Roraima (RR) and Sao Paulo (SP) by now.</p> <h3>EXPORT</h3>
<p>&quot;test_ie&quot; is exported by default. &quot;canon_ie&quot;, &quot;format_ie&quot;, &quot;random_ie&quot; and &quot;parse_ie&quot; can be exported on demand.</p> <h2>DETAILS</h2>
<p>Each state has its own rules for IE numbers. In this section, we gloss over each one of these</p> <h3>AC</h3>
<p>The state of Acre uses:</p>
<ul> <li>13-digits number</li> <li>the last two are check digits</li> <li>the usual formatting is like '01.004.823/001-12'</li> <li>if the IE-AC number is decomposed into digits like this  <pre>  a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 a_9 a_10 a_11 d_1 d_2
    </pre> <p>it is correct if</p>  <pre>  a_1 a_2 = 0 1
    </pre> <p>(that is, it always begin with &quot;01&quot;) and if it satisfies the check equations:</p>  <pre>  4 a_1 + 3 a_2 + 2 a_3 + 9 a_4  + 8 a_5  + 7 a_6 + 6 a_7 +
                  5 a_8 + 4 a_9 + 3 a_10 + 2 a_11 +   d_1   = 0 (mod 11) or
                                                            = 1 (mod 11) (if d_1 = 0)
  5 a_1 + 4 a_2 + 3 a_3 + 2 a_4  + 9 a_5  + 8 a_6 + 7 a_7 +
          6 a_8 + 5 a_9 + 4 a_10 + 3 a_11 + 2 d_1 +   d_2  = 0 (mod 11) or
                                                           = 1 (mod 11) (if d_2 = 0)
    </pre> </li>
</ul> <h3>AL</h3>
<p>The state of Alagoas uses:</p>
<ul> <li>9-digits number</li> <li>the last one is a check digit</li> <li>the usual formatting is like '24.000.004-8'</li> <li>if the IE-AL number is decomposed into digits like this  <pre>  a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 d_1
    </pre> <p>it is correct if it always begin with &quot;24&quot; (the code for the state of Alagoas),</p>  <pre>  a_1 a_2 = 2 4
    </pre> <p>if the following digit identifies a valid company type</p>  <pre>  0 - &quot;normal&quot;
  1 - &quot;normal&quot;
  3 - &quot;produtor rural&quot;
  5 - &quot;substituta&quot;
  6 - &quot;empresa pequeno porte&quot;
  7 - &quot;micro empresa ambulante&quot;
  8 - &quot;micro empresa&quot;
  9 - &quot;especial&quot;
    </pre> <p>and if it satisfies the check equation:</p>  <pre>  ( 9 a_1 + 2 a_2 + 3 a_3 + 4 a_4 + 5 a_5
                    6 a_6 + 7 a_7 + 8 a_8 ) * 10 - d_1 = 0  (mod 11) or
                                                       = 10 (mod 11) (if d_1 = 0)
    </pre> </li>
</ul> <h3>AM</h3>
<p>The state of Amazonas uses:</p>
<ul> <li>9-digits number</li> <li>the last one is a check digit</li> <li>the usual formatting is like '11.111.111-0'</li> <li>if the IE-AM number is decomposed into digits like this  <pre>  a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 d_1
    </pre> <p>it is correct if it satisfies the check equation:</p>  <pre>  9 a_1 + 8 a_2 + 7 a_3 + 6 a_4 + 5 a_5
                    4 a_6 + 3 a_7 + 2 a_8   + d_1 = 0  (mod 11) or
                                                  = 1  (mod 11) (if d_1 = 0)
    </pre> </li>
</ul> <h3>BA</h3>
<p>The state of Bahia uses:</p>
<ul> <li>8-digits number</li> <li>the last two are check digits</li> <li>the usual formatting is like '123456-63'</li>
</ul> <h3>MA</h3>
<p>The state of Maranhão uses:</p>
<ul> <li>9-digits number</li> <li>the 9th is a check digit</li> <li>the usual formatting is like '12.000.038-5'</li> <li>if the IE-MA number is decomposed into digits like this  <pre>  a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 d_1
    </pre> <p>it is correct if it always begin with &quot;12&quot; (the code for the state of Maranhão),</p>  <pre>  a_1 a_2 = 1 2
    </pre> <p>and if it satisfies the check equation:</p>  <pre>  ( 9 a_1 + 8 a_2 + 7 a_3 + 6 a_4 + 5 a_5
                    4 a_6 + 3 a_7 + 2 a_8 ) - d_1 = 0  (mod 11) or
                                                  = 10 (mod 11) (if d_1 = 0)
    </pre> </li>
</ul> <h3>MG</h3>
<p>The state of Minas Gerais uses:</p>
<ul> <li>13-digits number</li> <li>the 11th and 12th are check digits</li> <li>the usual formatting is like '062.307.904/0081'</li> <li>to determine if IE/MG number is correct, the computation rules in  <pre>  http://www.sintegra.gov.br/Cad_Estados/cad_MG.html
    </pre> <p>must be followed. (Yes, they are boring and hard to describe.)</p> </li>
</ul> <h3>PR</h3>
<p>The state of Paraná uses:</p>
<ul> <li>10-digits number</li> <li>the 9th and 10th are check digits</li> <li>the usual formatting is like '123.45678-50'</li>
</ul> <h3>RO</h3>
<p>The state of Rondônia uses:</p>
<ul> <li>14-digits number</li> <li>the 14th is a check digit</li> <li>the usual formatting is like '0000000062521-3'</li> <li>if the IE-RO number is decomposed into digits like this  <pre>  a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 a_9 a_10 a_11 a_12 a_13 d_1
    </pre> <p>it is correct if it satisfies the check equation:</p>  <pre>  ( 6 a_1 + 5 a_2 + 4 a_3 + 3 a_4 + 2 a_5 +
    9 a_6 + 8 a_7 + 7 a_8 + 6 a_9 + 5 a_10 +
    4 a_11 + 3 a_12 + 2 a_13 + d_1            = 0  (mod 11) or
                                              = 1  (mod 11) if d_1 = 0
    </pre> </li>
</ul> <h3>RR</h3>
<p>The state of Roraima uses:</p>
<ul> <li>9-digits number</li> <li>the 9th is a check digit</li> <li>the usual formatting is like '24.006.628-1'</li> <li>if the IE-RR number is decomposed into digits like this  <pre>  a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8 d_1
    </pre> <p>it is correct if it always begin with &quot;24&quot; (the code for the state of Roraima),</p>  <pre>  a_1 a_2 = 2 4
    </pre> <p>and if it satisfies the check equation:</p>  <pre>  ( 1 a_1 + 2 a_2 + 3 a_3 + 4 a_4 + 5 a_5
                    6 a_6 + 7 a_7 + 8 a_8 ) - d_1 = 0  (mod 9)
    </pre> </li>
</ul> <h3>SP</h3>
<p>The state of São Paulo uses:</p>
<ul> <li>12-digits number</li> <li>the 9th and 12nd are check digits</li> <li>the usual formatting is like '110.042.490.114'</li>
</ul> <h2>BUGS</h2>
<ul> <li>This documentation is faulty</li> <li>If you want handling more than AC, AL, AM, MA, MG, PR, RO, RO and SP, you'll have to wait for the next releases</li> <li>The handling of IE-SP does not include yet the special rule for testing correctness of registrations of rural producers.</li> <li>the case of unfair digits must be handled satisfactorily (in this and other Business::BR::Ids modules)</li>
</ul> <h2>SEE ALSO</h2>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Business-BR-Ids By doing so, the author will receive your reports and patches, as well as the problem and solutions will be documented.</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2007 by A. R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 936:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Amapá'. Assuming CP1252</dd>
</dl>

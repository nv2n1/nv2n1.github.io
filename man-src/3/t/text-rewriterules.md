---
title: "Text::RewriteRules(3)"
name: "text-rewriterules"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-rewriterules/"
description: "Text::RewriteRules – A system to rewrite text using regexp-based rules"
---

<p>Text::RewriteRules – A system to rewrite text using regexp-based rules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::RewriteRules;
    RULES email
    \.==&gt; DOT 
    @==&gt; AT 
    ENDRULES
    print email("ambs@cpan.org") # prints ambs AT cpan DOT org
    RULES/m inc
    (\d+)=e=&gt; $1+1
    ENDRULES
    print inc("I saw 11 cats and 23 dogs") # prints I saw 12 cats and 24 dogs</code></pre><h2>ABSTRACT</h2>
<p>This module uses a simplified syntax for regexp-based rules for rewriting text. You define a set of rules, and the system applies them until no more rule can be applied.</p>
<p>Two variants are provided:</p>
<dl> 
<dt>1.</dt> 
<dd>traditional rewrite (RULES function):  <pre> while it is possible do substitute
 | apply first substitution rule
    </pre> </dd> 
<dt>2.</dt> 
<dd>cursor based rewrite (RULES/m function):  <pre> add a cursor to the beginning of the string
 while not reach end of string
 | apply substitute just after cursor and advance cursor
 | or advance cursor if no rule can be applied
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>A lot of computer science problems can be solved using rewriting rules.</p>
<p>Rewriting rules consist of mainly two parts: a regexp (LHS: Left Hand Side) that is matched with the text, and the string to use to substitute the content matched with the regexp (RHS: Right Hand Side).</p>
<p>Now, why don't use a simple substitute? Because we want to define a set of rules and match them again and again, until no more regexp of the LHS matches.</p>
<p>A point of discussion is the syntax to define this system. A brief discussion shown that some users would prefer a function to receive an hash with the rules, some other, prefer some syntax sugar.</p>
<p>The approach used is the last: we use &quot;Filter::Simple&quot; such that we can add a specific non-perl syntax inside the Perl script. This improves legibility of big rewriting rules systems.</p>
<p>This documentation is divided in two parts: first we will see the reference of the module. Kind of, what it does, with a brief explanation. Follows a tutorial which will be growing through time and releases.</p> <h2>SYNTAX REFERENCE</h2>
<p>Note: most of the examples are very stupid, but that is the easiest way to explain the basic syntax.</p>
<p>The basic syntax for the rewrite rules is a block, started by the keyword &quot;RULES&quot; and ended by the &quot;ENDRULES&quot;. Everything between them is handled by the module and interpreted as rules or comments.</p>
<p>The &quot;RULES&quot; keyword can handle a set of flags (we will see that later), and requires a name for the rule-set. This name will be used to define a function for that rewriting system.</p>

<pre>   RULES functioname
    ...
   ENDRULES
</pre>
<p>The function is defined in the main namespace where the &quot;RULES&quot; block appears.</p>
<p>In this block, each line can be a comment (Perl style), an empty line or a rule.</p> <h3>Basic Rule</h3>
<p>A basic rule is a simple substitution:</p>

<pre>  RULES foobar
  foo==&gt;bar
  ENDRULES
</pre>
<p>The arrow &quot;==&gt;&quot; is used as delimiter. At its left is the regexp to match, at the right side, the substitution. So, the previous block defines a &quot;foobar&quot; function that substitutes all &quot;foo&quot; by &quot;bar&quot;.</p>
<p>Although this can seems similar to a global substitution, it is not. With a global substitution you can't do an endless loop. With this module it is very simple. I know you will get the idea.</p>
<p>You can use the syntax of Perl both on the left and right hand side of the rule, including &quot;$1...&quot;.</p> <h3>Execution Rule</h3>
<p>If the Perl substitution supports execution, why not to support it, also? So, you got the idea. Here is an example:</p>

<pre>  RULES foo
  (\d+)b=e=&gt;'b' x $1
  (\d+)a=eval=&gt;'a' x ($1*2)
  ENDRULES
</pre>
<p>So, for any number followed by a &quot;b&quot;, we replace by that number of &quot;b's&quot;. For each number followed by an &quot;a&quot;, we replace them by twice that number of &quot;a's&quot;.</p>
<p>Also, you mean evaluation using an &quot;e&quot; or &quot;eval&quot; inside the arrow. I should remind you can mix all these rules together in the same rewriting system.</p> <h3>Conditional Rule</h3>
<p>On some cases we want to perform a substitution if the pattern matches <b>and</b> a set of conditions about that pattern (or not) are true.</p>
<p>For that, we use a three part rule. We have the common rule plus the condition part, separated from the rule by &quot;!!&quot;. These conditional rules can be applied both for basic and execution rules.</p>

<pre>  RULES translate
  ([[:alpha:]]+)=e=&gt;$dic{$1}!! exists($dic{$1})
  ENDRULES
</pre>
<p>The previous example would translate all words that exist on the dictionary.</p> <h3>Begin Rule</h3>
<p>Sometimes it is useful to change something on the string before starting to apply the rules. For that, there is a special rule named &quot;begin&quot; (or &quot;b&quot; for abbreviate) just with a RHS. This RHS is Perl code. Any Perl code. If you want to modify the string, use $_.</p>

<pre>  RULES foo
  =b=&gt; $_.=&quot; END&quot;
  ENDRULES
</pre> <h3>Last Rule</h3>
<p>As you use &quot;last&quot; on Perl to skip the remaining code on a loop, you can also call a &quot;last&quot; (or &quot;l&quot;) rule when a specific pattern matches.</p>
<p>Like the &quot;begin&quot; rule with only a RHS, the &quot;last&quot; rule has only a LHS:</p>

<pre>  RULES foo
  foobar=l=&gt;
  ENDRULES
</pre>
<p>This way, the rules iterate until the string matches with &quot;foobar&quot;.</p>
<p>You can also supply a condition in a last rule:</p>

<pre>  RULES bar
  f(o+)b(a+)r=l=&gt; !! length($1) == 2 * length($2);
</pre> <h3>Rules with /x mode</h3>
<p>It is possible to use the regular expressions /x mode in the rewrite rules. In this case:</p>
<dl> 
<dt>1.</dt> 
<dd>there must be an empty line between rules</dd> 
<dt>2.</dt> 
<dd>you can insert space and line breaks into the regular expression:  <pre> RULES/x f1
 (\d+) 
 (\d{3}) 
 (000) 
 ==&gt;$1 milhao e $2 mil!! $1 == 1
 ENDRULES
    </pre> </dd>
</dl> <h2>POWER EXPRESSIONS</h2>
<p>To facilitate matching complex languages Text::RewriteRules defines a set of regular expressions that you can use (without defining them).</p> <h3>Parenthesis</h3>
<p>There are three kind of usual parenthesis: the standard parenthesis, brackets or curly braces. You can match a balanced string of parenthesis using the power expressions &quot;[[:PB:]]&quot;, &quot;[[:BB:]]&quot; and &quot;[[:CBB:]]&quot; for these three kind of parenthesis.</p>
<p>For instance, if you apply this rule:</p>

<pre>   [[:BB:]]==&gt;foo
</pre>
<p>to this string</p>

<pre>  something [ a [ b] c [d ]] and something more
</pre>
<p>then, you will get</p>

<pre>  something foo and something more
</pre>
<p>Note that if you apply it to</p>

<pre>  something [[ not ] balanced [ here
</pre>
<p>then you will get</p>

<pre>  something [foo balanced [ here
</pre> <h3>XML tags</h3>
<p>The power expression &quot;[[:XML:]]&quot; match a XML tag (with or without children XML tags. Note that this expression matches only well formed XML tags.</p>
<p>As an example, the rule</p>

<pre>  [[:XML:]]=&gt;tag
</pre>
<p>applied to the string</p>

<pre>  &lt;a&gt;&lt;b&gt;&lt;/a&gt;&lt;/b&gt; and &lt;more&gt;&lt;img src=&quot;foo&quot;/&gt;&lt;/more&gt;
</pre>
<p>will result in</p>

<pre>  &lt;a&gt;&lt;b&gt;&lt;/a&gt;&lt;/b&gt; and tag
</pre> <h2>TUTORIAL</h2>
<p>At the moment, just a set of commented examples.</p>
<p>Example1 -- from number to portuguese words (using traditional rewriting)</p>
<p>Example2 -- Naif translator (using cursor-based rewriting)</p> <h2>Conversion between numbers and words</h2>
<p>Yes, you can use Lingua::PT::Nums2Words and similar (for other languages). Meanwhile, before it existed we needed to write such a conversion tool.</p>
<p>Here I present a subset of the rules (for numbers bellow 1000). The generated text is Portuguese but I think you can get the idea. I'll try to create a version for English very soon.</p>
<p>You can check the full code on the samples directory (file &quot;num2words&quot;).</p>

<pre>  use Text::RewriteRules;
  RULES num2words
  100==&gt;cem 
  1(\d\d)==&gt;cento e $1 
  0(\d\d)==&gt;$1
  200==&gt;duzentos 
  300==&gt;trezentos 
  400==&gt;quatrocentos 
  500==&gt;quinhentos 
  600==&gt;seiscentos 
  700==&gt;setecentos 
  800==&gt;oitocentos 
  900==&gt;novecentos 
  (\d)(\d\d)==&gt;${1}00 e $2
  10==&gt;dez 
  11==&gt;onze 
  12==&gt;doze 
  13==&gt;treze 
  14==&gt;catorze 
  15==&gt;quinze 
  16==&gt;dezasseis 
  17==&gt;dezassete 
  18==&gt;dezoito 
  19==&gt;dezanove 
  20==&gt;vinte 
  30==&gt;trinta 
  40==&gt;quarenta 
  50==&gt;cinquenta 
  60==&gt;sessenta 
  70==&gt;setenta 
  80==&gt;oitenta 
  90==&gt;noventa 
  0(\d)==&gt;$1
  (\d)(\d)==&gt;${1}0 e $2
  1==&gt;um 
  2==&gt;dois 
  3==&gt;três 
  4==&gt;quatro 
  5==&gt;cinco 
  6==&gt;seis 
  7==&gt;sete 
  8==&gt;oito 
  9==&gt;nove 
  0$==&gt;zero 
  0==&gt; 
    ==&gt; 
   ,==&gt;,
  ENDRULES
  num2words(123); # returns &quot;cento e vinte e três&quot;
</pre> <h3>Naif translator (using cursor-based rewriting)</h3>
<pre> use Text::RewriteRules;
 %dict=(driver=&gt;&quot;motorista&quot;,
        the=&gt;&quot;o&quot;,
        of=&gt;&quot;de&quot;,
        car=&gt;&quot;carro&quot;);
 $word='\b\w+\b';
 if( b(a(&quot;I see the Driver of the car&quot;)) eq &quot;(I) (see) o Motorista do carro&quot; )
      {print &quot;ok\n&quot;}
 else {print &quot;ko\n&quot;}
 RULES/m a
 ($word)==&gt;$dict{$1}!!                  defined($dict{$1})
 ($word)=e=&gt; ucfirst($dict{lc($1)}) !!  defined($dict{lc($1)})
 ($word)==&gt;($1)
 ENDRULES
 RULES/m b
 \bde o\b==&gt;do
 ENDRULES
</pre> <h2>AUTHOR</h2>
<p>Alberto Simões, &quot;&lt;ambs@cpan.org&gt;&quot;</p>
<p>José João Almeida, &quot;&lt;jjoao@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>We know documentation is missing and you all want to use this module. In fact we are using it a lot, what explains why we don't have the time to write documentation.</p>
<p>Please report any bugs or feature requests to &quot;bug-text-rewrite@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Damian Conway for Filter::Simple</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2004-2012 Alberto Simões and José João Almeida, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

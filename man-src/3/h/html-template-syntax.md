---
title: "HTML::Template::SYNTAX(3)"
name: "html-template-syntax"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-syntax/"
description: "HTML::Template::SYNTAX – syntax of html template language for HTML::Template"
---

<p>HTML::Template::SYNTAX – syntax of html template language for HTML::Template</p> <h2>SYNOPSIS</h2>
<p>This help is only on syntax of html template files. For perl interface of HTML::Template::Pro you should see "SYNOPSIS" in HTML::Template::PerlInterface.</p><p>First you make a template - this is just a normal HTML file with a few extra tags, the simplest being &lt;TMPL_VAR&gt;</p><p>For example, test.tmpl:</p><pre><code>  &lt;html&gt;
  &lt;head&gt;&lt;title&gt;Test Template&lt;/title&gt;
  &lt;body&gt;
  My Home Directory is &lt;TMPL_VAR NAME=HOME&gt;
  &lt;p&gt;
  My Path is set to &lt;TMPL_VAR NAME=PATH&gt;
  &lt;/body&gt;
  &lt;/html&gt;</code></pre><p>Now define the value for HOME and PATH, for example, in perl it will look like</p><pre><code>  $template-&gt;param(HOME =&gt; $ENV{HOME});
  $template-&gt;param(PATH =&gt; $ENV{PATH});</code></pre><p>and process the template. If all is well in the universe this should show something like this in your browser:</p><pre><code>  My Home Directory is /home/some/directory
  My Path is set to /bin;/usr/bin</code></pre><h2>DESCRIPTION</h2>
<p>This module attempts to make using HTML templates simple and natural. It extends standard HTML with a few new HTML-esque tags - &lt;TMPL_VAR&gt;, &lt;TMPL_LOOP&gt;, &lt;TMPL_INCLUDE&gt;, &lt;TMPL_IF&gt;, &lt;TMPL_ELSE&gt; and &lt;TMPL_UNLESS&gt;. (HTML::Template::Pro also supports &lt;TMPL_ELSIF&gt; tag.) The file written with HTML and these new tags is called a template. It is usually saved separate from your script - possibly even created by someone else! Using this module you fill in the values for the variables, loops and branches declared in the template. This allows you to separate design - the HTML - from the data, which you generate in the Perl script.</p>
<p>This module is licensed under the (L)GPL or perl license. See the LICENSE section below for more details.</p> <h2>TUTORIAL</h2>
<p>If you're new to HTML::Template, I suggest you start with the introductory article available on the HTML::Template website:</p>

<pre>   http://html-template.sourceforge.net
</pre> <h2>MOTIVATION</h2>
<p>It is true that there are a number of packages out there to do HTML templates. On the one hand you have things like HTML::Embperl which allows you freely mix Perl with HTML. On the other hand lie home-grown variable substitution solutions. Hopefully the module can find a place between the two.</p>
<p>One advantage of this module over a full HTML::Embperl-esque solution is that it enforces an important divide - design and programming. By limiting the programmer to just using simple variables and loops in the HTML, the template remains accessible to designers and other non-perl people. The use of HTML-esque syntax goes further to make the format understandable to others. In the future this similarity could be used to extend existing HTML editors/analyzers to support HTML::Template.</p>
<p>An advantage of this module over home-grown tag-replacement schemes is the support for loops. In my work I am often called on to produce tables of data in html. Producing them using simplistic HTML templates results in CGIs containing lots of HTML since the HTML itself cannot represent loops. The introduction of loop statements in the HTML simplifies this situation considerably. The designer can layout a single row and the programmer can fill it in as many times as necessary - all they must agree on is the parameter names.</p>
<p>For all that, I think the best thing about this module is that it does just one thing and it does it quickly and carefully. It doesn't try to replace Perl and HTML, it just augments them to interact a little better. And it's pretty fast.</p> <h2>THE TAGS</h2> <h3>GENERAL TAG SYNTAX</h3>
<p>A generic HTML::Template tag that is supported by HTML::Template::Pro looks like &lt;TMPL_SOMETHING A=&quot;B&quot; [C=&quot;D&quot; ...]&gt;. Tags are case-insensitve: &lt;tmpl_something a=&quot;B&quot; [c=&quot;D&quot; ...]&gt; is acceptable. Single quotes can be used, &lt;TMPL_SOMETHING A='B' [C='D' ...]&gt; quotes can be omitted, &lt;TMPL_SOMETHING A=B ... &gt; and option name could be often guessed as in &lt;TMPL_SOMETHING B&gt;.</p>
<p>template tags could be decorated as html comments &lt;!-- TMPL_SOMETHING A=&quot;B&quot; --&gt;</p>
<p>Also, as HTML::Template::Pro extension (starting from version 0.90), template tags could also be decorated as xml &lt;TMPL_SOMETHING A=&quot;B&quot; /&gt;</p>
<p>See NOTES.</p> <h3>TMPL_VAR</h3>
<pre>  &lt;TMPL_VAR NAME=&quot;PARAMETER_NAME&quot;&gt;
</pre>
<p>The &lt;TMPL_VAR&gt; tag is very simple. For each &lt;TMPL_VAR&gt; tag in the template you call $template-&gt;param(PARAMETER_NAME =&gt; &quot;VALUE&quot;). When the template is output the &lt;TMPL_VAR&gt; is replaced with the VALUE text you specified. If you don't set a parameter it just gets skipped in the output.</p>
<p>Optionally you can use the &quot;ESCAPE=HTML&quot; option in the tag to indicate that you want the value to be HTML-escaped before being returned from output (the old ESCAPE=1 syntax is still supported). This means that the &quot;, &lt;, &gt;, and &amp; characters get translated into &amp;quot;, &amp;lt;, &amp;gt; and &amp;amp; respectively. This is useful when you want to use a TMPL_VAR in a context where those characters would cause trouble. Example:</p>

<pre>   &lt;input name=param type=text value=&quot;&lt;TMPL_VAR NAME=&quot;PARAM&quot;&gt;&quot;&gt;
</pre>
<p>If you called param() with a value like sam&quot;my you'll get in trouble with HTML's idea of a double-quote. On the other hand, if you use ESCAPE=HTML, like this:</p>

<pre>   &lt;input name=param type=text value=&quot;&lt;TMPL_VAR ESCAPE=HTML NAME=&quot;PARAM&quot;&gt;&quot;&gt;
</pre>
<p>You'll get what you wanted no matter what value happens to be passed in for param. You can also write ESCAPE=&quot;HTML&quot;, ESCAPE='HTML' and ESCAPE='1'.</p>
<p>&quot;ESCAPE=0&quot; and &quot;ESCAPE=NONE&quot; turn off escaping, which is the default behavior.</p>
<p>There is also the &quot;ESCAPE=URL&quot; option which may be used for VARs that populate a URL. It will do URL escaping, like replacing ' ' with '+' and '/' with '%2F'.</p>
<p>There is also the &quot;ESCAPE=JS&quot; option which may be used for VARs that need to be placed within a Javascript string. All \n, \r, ' and &quot; characters are escaped.</p>
<p>You can assign a default value to a variable with the DEFAULT attribute. For example, this will output &quot;the devil gave me a taco&quot; if the &quot;who&quot; variable is not set.</p>

<pre>  The &lt;TMPL_VAR NAME=WHO DEFAULT=devil&gt; gave me a taco.
</pre> <h3>TMPL_LOOP</h3>
<pre>  &lt;TMPL_LOOP NAME=&quot;LOOP_NAME&quot;&gt; ... &lt;/TMPL_LOOP&gt;
</pre>
<p>The &lt;TMPL_LOOP&gt; tag is a bit more complicated than &lt;TMPL_VAR&gt;. The &lt;TMPL_LOOP&gt; tag allows you to delimit a section of text and give it a name. Inside this named loop you place &lt;TMPL_VAR&gt;s. Now you pass to param() a list (an array ref) of parameter assignments (hash refs) for this loop. The loop iterates over the list and produces output from the text block for each pass. Unset parameters are skipped. Here's an example:</p>

<pre> In the template:
   &lt;TMPL_LOOP NAME=EMPLOYEE_INFO&gt;
      Name: &lt;TMPL_VAR NAME=NAME&gt; &lt;br&gt;
      Job:  &lt;TMPL_VAR NAME=JOB&gt;  &lt;p&gt;
   &lt;/TMPL_LOOP&gt;
 In the script:
   $template-&gt;param(EMPLOYEE_INFO =&gt; [ 
                                       { name =&gt; 'Sam', job =&gt; 'programmer' },
                                       { name =&gt; 'Steve', job =&gt; 'soda jerk' },
                                     ]
                   );
   print $template-&gt;output();
  
 The output in a browser:
   Name: Sam
   Job: programmer
   Name: Steve
   Job: soda jerk
</pre>
<p>As you can see above the &lt;TMPL_LOOP&gt; takes a list of variable assignments and then iterates over the loop body producing output.</p>
<p>Often you'll want to generate a &lt;TMPL_LOOP&gt;'s contents programmatically. Here's an example of how this can be done (many other ways are possible!):</p>

<pre>   # a couple of arrays of data to put in a loop:
   my @words = qw(I Am Cool);
   my @numbers = qw(1 2 3);
   my @loop_data = ();  # initialize an array to hold your loop
   while (@words and @numbers) {
     my %row_data;  # get a fresh hash for the row data
     # fill in this row
     $row_data{WORD} = shift @words;
     $row_data{NUMBER} = shift @numbers;
 
     # the crucial step - push a reference to this row into the loop!
     push(@loop_data, \%row_data);
   }
   # finally, assign the loop data to the loop param, again with a
   # reference:
   $template-&gt;param(THIS_LOOP =&gt; \@loop_data);
</pre>
<p>The above example would work with a template like:</p>

<pre>   &lt;TMPL_LOOP NAME=&quot;THIS_LOOP&quot;&gt;
      Word: &lt;TMPL_VAR NAME=&quot;WORD&quot;&gt;     &lt;br&gt;
      Number: &lt;TMPL_VAR NAME=&quot;NUMBER&quot;&gt; &lt;p&gt;
   &lt;/TMPL_LOOP&gt;
</pre>
<p>It would produce output like:</p>

<pre>   Word: I
   Number: 1
   Word: Am
   Number: 2
   Word: Cool
   Number: 3
</pre>
<p>&lt;TMPL_LOOP&gt;s within &lt;TMPL_LOOP&gt;s are fine and work as you would expect. If the syntax for the param() call has you stumped, here's an example of a param call with one nested loop:</p>

<pre>  $template-&gt;param(LOOP =&gt; [
                            { name =&gt; 'Bobby',
                              nicknames =&gt; [
                                            { name =&gt; 'the big bad wolf' }, 
                                            { name =&gt; 'He-Man' },
                                           ],
                            },
                           ],
                  );
</pre>
<p>Basically, each &lt;TMPL_LOOP&gt; gets an array reference. Inside the array are any number of hash references. These hashes contain the name=&gt;value pairs for a single pass over the loop template.</p>
<p>Inside a &lt;TMPL_LOOP&gt;, the only variables that are usable are the ones from the &lt;TMPL_LOOP&gt;. The variables in the outer blocks are not visible within a template loop. For the computer-science geeks among you, a &lt;TMPL_LOOP&gt; introduces a new scope much like a perl subroutine call. If you want your variables to be global you can use 'global_vars' option to <b>new()</b> described below.</p> <h3>TMPL_INCLUDE</h3>
<pre>  &lt;TMPL_INCLUDE NAME=&quot;filename.tmpl&quot;&gt;
  &lt;TMPL_INCLUDE EXPR=&quot;function_call, variable, expression&quot; DEFAULT='some_file'&gt;
</pre>
<p>This tag includes a template directly into the current template at the point where the tag is found. The included template contents are used exactly as if its contents were physically included in the master template.</p>
<p>The file specified can be an absolute path (beginning with a '/' under Unix, for example). If it isn't absolute, the path to the enclosing file is tried first. After that the path in the environment variable HTML_TEMPLATE_ROOT is tried, if it exists. Next, the &quot;path&quot; option is consulted, first as-is and then with HTML_TEMPLATE_ROOT prepended if available. As a final attempt, the filename is passed to <b>open()</b> directly. See below for more information on HTML_TEMPLATE_ROOT and the &quot;path&quot; option to <b>new()</b>.</p>
<p>As a protection against infinitly recursive includes, an arbitrary limit of 10 levels deep is imposed. You can alter this limit with the &quot;max_includes&quot; option. See the entry for the &quot;max_includes&quot; option below for more details.</p>
<p>For the &lt;TMPL_INCLUDE EXPR=&quot;..&quot;&gt; see &quot;INCLUDE extension to Expr&quot; for more details.</p> <h3>TMPL_IF</h3>
<pre>  &lt;TMPL_IF NAME=&quot;PARAMETER_NAME&quot;&gt; ... &lt;/TMPL_IF&gt;
</pre>
<p>The &lt;TMPL_IF&gt; tag allows you to include or not include a block of the template based on the value of a given parameter name. If the parameter is given a value that is true for Perl - like '1' - then the block is included in the output. If it is not defined, or given a false value - like '0' - then it is skipped. The parameters are specified the same way as with TMPL_VAR.</p>
<p>Example Template:</p>

<pre>   &lt;TMPL_IF NAME=&quot;BOOL&quot;&gt;
     Some text that only gets displayed if BOOL is true!
   &lt;/TMPL_IF&gt;
</pre>
<p>Now if you call $template-&gt;param(BOOL =&gt; 1) then the above block will be included by output.</p>
<p>&lt;TMPL_IF&gt; &lt;/TMPL_IF&gt; blocks can include any valid HTML::Template construct - VARs and LOOPs and other IF/ELSE blocks. Note, however, that intersecting a &lt;TMPL_IF&gt; and a &lt;TMPL_LOOP&gt; is invalid.</p>

<pre>   Not going to work:
   &lt;TMPL_IF BOOL&gt;
      &lt;TMPL_LOOP SOME_LOOP&gt;
   &lt;/TMPL_IF&gt;
      &lt;/TMPL_LOOP&gt;
</pre>
<p>If the name of a TMPL_LOOP is used in a TMPL_IF, the IF block will output if the loop has at least one row. Example:</p>

<pre>  &lt;TMPL_IF LOOP_ONE&gt;
    This will output if the loop is not empty.
  &lt;/TMPL_IF&gt;
  &lt;TMPL_LOOP LOOP_ONE&gt;
    ....
  &lt;/TMPL_LOOP&gt;
</pre>
<p>WARNING: Much of the benefit of HTML::Template is in decoupling your Perl and HTML. If you introduce numerous cases where you have TMPL_IFs and matching Perl <b>if()</b>s, you will create a maintenance problem in keeping the two synchronized. I suggest you adopt the practice of only using TMPL_IF if you can do so without requiring a matching <b>if()</b> in your Perl code.</p> <h3>TMPL_ELSIF</h3>
<pre>  &lt;TMPL_IF NAME=&quot;PARAMETER_NAME1&quot;&gt; ... 
  &lt;TMPL_ELSIF NAME=&quot;PARAMETER_NAME2&quot;&gt; ... 
  &lt;TMPL_ELSIF NAME=&quot;PARAMETER_NAME3&quot;&gt; ... 
  &lt;TMPL_ELSE&gt; ... &lt;/TMPL_IF&gt;
</pre>
<p>WARNING: TMPL_ELSIF is a HTML::Template::Pro extension! It is not supported in HTML::Template (as of 2.9).</p> <h3>TMPL_ELSE</h3>
<pre>  &lt;TMPL_IF NAME=&quot;PARAMETER_NAME&quot;&gt; ... &lt;TMPL_ELSE&gt; ... &lt;/TMPL_IF&gt;
</pre>
<p>You can include an alternate block in your TMPL_IF block by using TMPL_ELSE. NOTE: You still end the block with &lt;/TMPL_IF&gt;, not &lt;/TMPL_ELSE&gt;!</p>

<pre>   Example:
   &lt;TMPL_IF BOOL&gt;
     Some text that is included only if BOOL is true
   &lt;TMPL_ELSE&gt;
     Some text that is included only if BOOL is false
   &lt;/TMPL_IF&gt;
</pre> <h3>TMPL_UNLESS</h3>
<pre>  &lt;TMPL_UNLESS NAME=&quot;PARAMETER_NAME&quot;&gt; ... &lt;/TMPL_UNLESS&gt;
</pre>
<p>This tag is the opposite of &lt;TMPL_IF&gt;. The block is output if the CONTROL_PARAMETER is set false or not defined. You can use &lt;TMPL_ELSE&gt; with &lt;TMPL_UNLESS&gt; just as you can with &lt;TMPL_IF&gt;.</p>

<pre>  Example:
  &lt;TMPL_UNLESS BOOL&gt;
    Some text that is output only if BOOL is FALSE.
  &lt;TMPL_ELSE&gt;
    Some text that is output only if BOOL is TRUE.
  &lt;/TMPL_UNLESS&gt;
</pre>
<p>If the name of a TMPL_LOOP is used in a TMPL_UNLESS, the UNLESS block output if the loop has zero rows.</p>

<pre>  &lt;TMPL_UNLESS LOOP_ONE&gt;
    This will output if the loop is empty.
  &lt;/TMPL_UNLESS&gt;
  
  &lt;TMPL_LOOP LOOP_ONE&gt;
    ....
  &lt;/TMPL_LOOP&gt;
</pre> <h3>NOTES</h3>
<p>HTML::Template's tags are meant to mimic normal HTML tags. However, they are allowed to &quot;break the rules&quot;. Something like:</p>

<pre>   &lt;img src=&quot;&lt;TMPL_VAR IMAGE_SRC&gt;&quot;&gt;
</pre>
<p>is not really valid HTML, but it is a perfectly valid use and will work as planned.</p>
<p>The &quot;NAME=&quot; in the tag is optional, although for extensibility's sake I recommend using it. Example - &quot;&lt;TMPL_LOOP LOOP_NAME&gt;&quot; is acceptable.</p>
<p>If you're a fanatic about valid HTML and would like your templates to conform to valid HTML syntax, you may optionally type template tags in the form of HTML comments. This may be of use to HTML authors who would like to validate their templates' HTML syntax prior to HTML::Template processing, or who use DTD-savvy editing tools.</p>

<pre>  &lt;!-- TMPL_VAR NAME=PARAM1 --&gt;
</pre>
<p>In order to realize a dramatic savings in bandwidth, the standard (non-comment) tags will be used throughout this documentation.</p> <h2>EXPR EXTENSION</h2>
<p>This module supports an extension to HTML::Template which allows expressions in the template syntax which was implemented in HTML::Template::Expr. See HTML::Template::Expr for details.</p>
<p>Expression support includes comparisons, math operations, string operations and a mechanism to allow you add your own functions at runtime. The basic syntax is:</p>

<pre>   &lt;TMPL_IF EXPR=&quot;banana_count &gt; 10&quot;&gt;
     I've got a lot of bananas.
   &lt;/TMPL_IF&gt;
</pre>
<p>This will output &quot;I've got a lot of bananas&quot; if you call:</p>

<pre>   $template-&gt;param(banana_count =&gt; 100);
</pre>
<p>In your script. &lt;TMPL_VAR&gt;s also work with expressions:</p>

<pre>   I'd like to have &lt;TMPL_VAR EXPR=&quot;banana_count * 2&quot;&gt; bananas.
</pre>
<p>This will output &quot;I'd like to have 200 bananas.&quot; with the same <b>param()</b> call as above.</p> <h2>BASIC SYNTAX</h2> <h3>Variables</h3>
<p>Variables are unquoted alphanumeric strings with the same restrictions as variable names in HTML::Template. Their values are set through <b>param()</b>, just like normal HTML::Template variables. For example, these two lines are equivalent:</p>

<pre>   &lt;TMPL_VAR EXPR=&quot;foo&quot;&gt;
  
   &lt;TMPL_VAR NAME=&quot;foo&quot;&gt;
</pre> <h3>Emiliano Bruni extension to Expr</h3>
<p>original HTML::Template allows almost arbitrary chars in parameter names, but original HTML::Template::Expr (as to 0.04) allows variables in the 'EXPR' tag to be only m![A-Za-z_][A-Za-z0-9_]*!.</p>
<p>With this extension, arbitrary chars can be used in variable name inside the 'EXPR' tag if bracketed in ${}, as, for example, EXPR=&quot;${foo.bar} eq 'a'&quot;. Note that old bracketing into {} is considered obsolete, as it will clash with JSON assignments like A = { &quot;key&quot; =&gt; &quot;val&quot; }.</p>
<p>COMPATIBILITY WARNING. Currently, this extension is not present in HTML::Template::Expr (as of 0.04).</p> <h3>INCLUDE extension to Expr</h3>
<p>With this extension, you can write something like &lt;TMPL_INCLUDE EXPR=&quot;variable&quot;&gt; <br/> or &lt;TMPL_INCLUDE EXPR=&quot;<b>function_call()</b>&quot;&gt;, or even &lt;TMPL_INCLUDE EXPR=&quot;function_call(VAR1,VAR2,<b>func2()</b>) DEFAULT='some_file'&quot;&gt;</p>
<p>SECURITY WARNING. Using of this extension with untrasted values of variables is a potential security leak (as in &lt;TMPL_INCLUDE EXPR=&quot;USER_INPUT&quot;&gt; with USER_INPUT='/etc/passwd'). Omit it unless you know what you are doing.</p>
<p>COMPATIBILITY WARNING. Currently, this extension is not present in HTML::Template::Expr (as of 0.04).</p> <h3>Constants</h3>
<p>Numbers are unquoted strings of numbers and may have a single &quot;.&quot; to indicate a floating point number. For example:</p>

<pre>   &lt;TMPL_VAR EXPR=&quot;10 + 20.5&quot;&gt;
</pre>
<p>String constants must be enclosed in quotes, single or double. For example:</p>

<pre>   &lt;TMPL_VAR EXPR=&quot;sprintf('%d', foo)&quot;&gt;
</pre>
<p>Note that the original parser of HTML::Template::Expr is currently (0.04) rather simple, so if you need backward compatibility all compound expressions must be parenthesized.</p>
<p>Backward compatible examples:</p>

<pre>   &lt;TMPL_VAR EXPR=&quot;(10 + foo) / bar&quot;&gt;
   &lt;TMPL_IF EXPR=&quot;(foo % 10) &gt; (bar + 1)&quot;&gt;
</pre>
<p>Nevertheless, in HTML::Template::Pro, you can safely write things like</p>

<pre>   &lt;TMPL_VAR EXPR=&quot;1+2*foo/bar^2 &quot;&gt;
</pre>
<p>with proper priority of operations.</p>
<p>Pattern in a regular expression must be enclosed with &quot;/&quot;:</p>

<pre>   &lt;TMPL_VAR EXPR=&quot;foo =~ /bar/&quot;&gt;
</pre> <h2>COMPARISON</h2>
<p>Here's a list of supported comparison operators:</p>
<dl> 
<dt>•</dt> 
<dd>Numeric Comparisons</dd>
</dl> <ul> <li>&lt;</li> <li>&gt;</li> <li>==</li> <li>!=</li> <li>&gt;=</li> <li>&lt;=</li> <li>&lt;=&gt;</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>String Comparisons</dd>
</dl> <ul> <li>gt</li> <li>lt</li> <li>eq</li> <li>ne</li> <li>ge</li> <li>le</li> <li>cmp</li>
</ul>  <h2>MATHEMATICS</h2>
<p>The basic operators are supported:</p>
<ul> <li>+</li> <li>-</li> <li>*</li> <li>/</li> <li>%</li> <li>^ (not supported in HTML::Template::Expr)</li>
</ul>
<p>There are also some mathy functions. See the FUNCTIONS section below.</p> <h2>LOGIC</h2>
<p>Boolean logic is available:</p>
<ul> <li>&amp;&amp; (synonym: and)</li> <li>|| (synonym: or)</li>
</ul> <h2>REGULAR EXPRESSION SUPPORT</h2>
<p>regexp support is added to HTML::Template::Expr and HTML::Template::Pro by Stanislav Yadykin &lt;tosick at altlinux.ru&gt;. Currently it is not included in official distribution of HTML::Template::Expr.</p>
<p>Standard regexp syntax:</p>
<ul> <li>=~</li> <li>!~</li>
</ul> <h2>FUNCTIONS</h2>
<p>The following functions are available to be used in expressions. See perldoc perlfunc for details.</p>
<ul> <li>sprintf</li> <li>substr (2 and 3 arg versions only)</li> <li>lc</li> <li>lcfirst</li> <li>uc</li> <li>ucfirst</li> <li>length</li> <li>defined</li> <li>abs</li> <li>atan2</li> <li>cos</li> <li>exp</li> <li>hex</li> <li>int</li> <li>log</li> <li>oct</li> <li>rand</li> <li>sin</li> <li>sqrt</li> <li>srand</li>
</ul>
<p>All functions must be called using full parenthesis. For example, this is a syntax error:</p>

<pre>   &lt;TMPL_IF expr=&quot;defined foo&quot;&gt;
</pre>
<p>But this is good:</p>

<pre>   &lt;TMPL_IF expr=&quot;defined(foo)&quot;&gt;
</pre> <h2>EXPR: DEFINING NEW FUNCTIONS</h2>
<p>You may also define functions of your own. See HTML::Template::PerlInterface for details.</p> <h2>AUTHOR</h2>
<p>Sam Tregar, sam@tregar.com (Main text)</p>
<p>I. Vlasenko, &lt;viy@altlinux.org&gt; (Pecularities of HTML::Template::Pro)</p> <h2>LICENSE</h2>
<pre>  HTML::Template : A module for using HTML Templates with Perl
  Copyright (C) 2000-2008 Sam Tregar (sam@tregar.com)
  This module is free software; you can redistribute it and/or modify it
  under the terms of either:
  a) the GNU General Public License as published by the Free Software
  Foundation; either version 2, or (at your option) any later version,
  
  or
  b) the &quot;Artistic License&quot; which comes with this module.
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See either
  the GNU General Public License or the Artistic License for more details.
  You should have received a copy of the Artistic License with this
  module, in the file ARTISTIC.  If not, I'll be glad to provide one.
  You should have received a copy of the GNU General Public License
  along with this program; if not, write to the Free Software
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307
  USA
</pre>

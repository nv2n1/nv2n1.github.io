---
title: "wml_faq(7)"
name: "wml_faq"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wml_faq/"
description: "WML FAQ – Frequently Asked Questions on WML"
---

<p>WML FAQ – Frequently Asked Questions on WML</p> <h2>DESCRIPTION</h2>
<p>This is the Frequently Asked Question (FAQ) list with answers on WML. It is divided into question/answer parts, each answering one particular topic.</p> <h3>General questions:</h3>
<dl> 
<dt><b>G01:</b> What is WML?</dt> 
 
<dt><b>G02:</b> WML is distributed as free software, does this mean I also can use it free of charge?</dt> 
 
<dt><b>G03:</b> Why is WML a toolkit of disjunct programs instead of one big integrated program?</dt> 
 
<dt><b>G04:</b> Which tools are included in the WML distribution?</dt> 
 
<dt><b>G05:</b> WML is as powerful as it can, but are there even any restrictions?</dt> 
 
<dt><b>G06:</b> Where do I find documentation?</dt> 
 
<dt><b>G07:</b> Is there any official support for WML?</dt> 
 
<dt><b>G08:</b> How I can I send a bug report to the author?</dt> 
 
<dt><b>G09:</b> I really want to use WML for textprocessing because it's such powerful, isn't it?</dt> 

</dl> <h3>Questions about passes:</h3>
<dl> 
<dt><b>P01:</b> How can I avoid conflicts with a particular WML pass?</dt> 
 
<dt><b>P02:</b> How can I avoid conflicts with a particular WML pass for only some areas of the input file?</dt> 
 
<dt><b>P03:</b> Is there a way to change pass order?</dt> 
 
<dt><b>P04:</b> Why shall I not change original pass order?</dt> 

</dl> <h3>Questions about include files:</h3>
<dl> 
<dt><b>I01:</b> How can I install or activate my own include files?</dt> 
 
<dt><b>I02:</b> How can I overwrite the knowledge of the info-tag from wml::std:info?</dt> 
 
<dt><b>I03:</b> How can I combine the gfont- with the href-tag?</dt> 
 
<dt><b>I04:</b> How can I combine the gfont- with the rollover-tag?</dt> 

</dl> <h3>Error messages:</h3>
<dl> 
<dt><b>E01:</b> Cannot load &quot;/tmp/wml...&quot; for unprotection</dt> 
 
<dt><b>E02:</b> ePerl:Error: Perl runtime error</dt> 

</dl> <h3>GENERAL QUESTIONS</h3>
<dl> 
<dt><b>G01: What is WML?</b></dt> 
<dd>WML is a free and extensible Webdesigner's off-line HTML generation toolkit for Unix, distributed under the GNU General Public License (GPL v2). <p>WML consists of a control frontend driving up to nine backends in a sequential pass-oriented filtering scheme. Each backend provides one particular core language. For maximum power WML additionally ships with a well-suited set of include files which provide higher-level features build on top of the backends core languages. While not trivial and idiot proof WML provides most of the core features real hackers always wanted for HTML generation.</p> </dd> 
<dt><b>G02: WML is distributed as free software, does this mean I also can use it free of charge?</b></dt> 
<dd>Yes, WML can be distributed free of charge and used free of charge without any exceptions. You can even use WML to generate a commercial website, no problem. But please give credit to the author where credit is due. Either by using <b>wml::std::info</b>(3) which includes a WML identifier or by explicitly saying somewhere on the generated website that you used WML. This just would be fair.</dd> 
<dt><b>G03: Why is WML a toolkit of disjunct programs instead of one big integrated program?</b></dt> 
<dd>The first reason is because WML was born out of the need to generate a huge webarea in spring 1997 (http://www.engelschall.com/sw/) and an appropriate tool had to be found in finite time. So the author decided to use maximum software leverage and just compiled a toolkit of existing programs and only programmed the missing stuff itself. <p>After this approach showed that WML is flexible and powerful enough as the solution to generate huge webareas, the author started to compactify it and stripped the toolkit to its essential parts. But it is still a toolkit, even when you have only one frontend to control the parts.</p> </dd> 
<dt><b>G04: Which tools are included in the WML distribution?</b></dt> 
<dd>Well, you certainly know &quot;wml&quot;, the front-end for WML. But there are other cool front-ends for the most useful tasks:</dd>
</dl> <dl> 
<dt>&quot;wmk&quot; - Website META Language Make</dt> 
<dd>Build your web pages without writing Makefiles.</dd> 
<dt>&quot;wmd&quot; - Website META Language Documentation Browser</dt> 
<dd>This is your visa for all the documentation you want.</dd> 
<dt>&quot;wmb&quot; - Website META Language Bug Reporting Tool</dt> 
<dd>The preferred way to report a bug, this tool will send a mail to the maintainer with your problem and the characteristics of your installation.</dd> 
<dt>&quot;wmu&quot; - Website META Language Upgrade Utility</dt> 
<dd>Upgrade and build new versions of WML like a charm, with the same options as those of your current installation.</dd>
</dl> 
<dl> 
<dt><b>G05: WML is as powerful as it can, but are there even any restrictions?</b></dt> 
<dd>Sure, WML has some restrictions which cannot be eliminated easily.</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>there is no real debugging mode which makes tracing back of problems very hard, especially for the ePerl pass. Currently the best way to debug is to use the <b>-p</b> option with args `1', then `12' then `123' etc. and comparing the result in each step.</dd> 
<dt>o</dt> 
<dd>the WML language is very complex because of the 9 independent languages which are used intermixed. Because of this WML is not easy to understand and use for the average webdesigner.</dd>
</dl> 
<dl> 
<dt><b>G06: Where do I find documentation?</b></dt> 

</dl> <dl> 
<dt>o</dt> 
<dd>Invoke the Documentation Browser by typing <i>wmd</i> and navigate through the installed documentation.</dd> 
<dt>o</dt> 
<dd>The WML Online documentation is located at <p>&lt;https://thewml.github.io/&gt;</p> <p>The webpages are the same as the ones viewed with <i>wmd</i>.</p> </dd>
</dl> 
<dl> 
<dt><b>G07: Is there any official support for WML?</b></dt> 
<dd>Yes, there is. First there is an official support mailing list for WML users:  <pre>  sw-wml@engelschall.com
    </pre> <p>Here you can reach the WML author Ralf S. Engelschall, the current maintainer Denis Barbier, and the other people who use WML and which can help you in case of problems. Use this forum to spread your WML-related ideas and suggestion, too. Feel free to ask anything WML-related you want.</p> <p>To subscribe to this Majordomo-controlled mailing list, just send an E-mail to majordomo@engelschall.com with only</p>  <pre>  subscribe sw-wml you@domain.dom
    </pre> <p>in the <i>body</i> (leave the subject empty). After sending this, Majordomo will respond with an authentication challenge which has to send back again for security reasons (to avoid that others subscribe you without your ok). Now you are successfully subscribed to this list.</p> <p>Second you can directly contact Ralf S. Engelschall &lt;rse@engelschall.com&gt; or Denis Barbier &lt;barbier@engelschall.com&gt; via E-mail in case of very important problems.</p> </dd> 
<dt><b>G08: How can I send a bug report to the author?</b></dt> 
<dd>You have four options:</dd>
</dl> <dl> 
<dt>Bug Reporting Tool WMb</dt> 
<dd>This is the recommended way because it automatically includes all parameters of your WML installation in the bug report which (most of the time) is essentially for the author to be able to successfully solve your problem. Just run the <i>wmb</i> program and enter your problem description. But make sure you have at least a workable E-mail link to the Internet, because WMb wants to send the bug report via E-mail to shlomif@shlomifish.org .</dd> 
<dt>Bug Reporting Webpage</dt> 
<dd>This is the general bug report webpage on <p>&lt;https://github.com/thewml/website-meta-language/issues&gt;</p> <p>for all programs from Ralf S. Engelschall. Please include your `wml -V3' output, too.</p> </dd> 
<dt>Mailing List</dt> 
<dd>This is the official support mailing list for WML which can be contacted via  <pre>  sw-wml@engelschall.com
    </pre> </dd> 
<dt>Direct Contact</dt> 
<dd>This is the last chance, if all others failed. Just send your problem directly to the maintainer via barbier@engelschall.com</dd>
</dl> 
<dl> 
<dt><b>G09: I really want to use WML for textprocessing because it's such powerful, isn't it?</b></dt> 
<dd>Yes, WML is, but only for HTML generation. <p>Although WML provides a lot of hot features (like Slicing or Diversion) one often also wants for textprocessing, WML is not a general textprocessing language. WML is HTML-dependend at a lot of edges and it lacks features which a text-processor really needs (like paragraph formatting, footnote support, etc). And even if you really decide to use WML for writing other stuff than HTML, you should be as crazy as you have time. Because WML is slow compared with any general textprocessing tool like TeX or even SGML-Tools. For its target format HTML this was and is never a problem, because the largest Webpage is never greater then approximately 10-100 KB. But for real textprocessing this size is peanuts.</p> <p>So, please don't think about using WML for text-processing, even if one of your primary target formats is HTML. Instead use a language like LaTeX2HTML, SDF or SGML-Tools to create the HTML format and <i>only post-process</i> this via WML. In other words: Use WML only for the dirty work of including the generated HTML stuff into your webpages. But don't think any longer about using WML as a text-processor.</p> </dd>
</dl> <h3>QUESTIONS ABOUT PASSES</h3>
<dl> 
<dt><b>P01: How can I avoid conflicts with a particular WML pass?</b></dt> 
<dd>When you are sure you don't need this particular pass, you can use WML option <b>-p</b> and just leave out the number of the pass.</dd> 
<dt><b>P02: How can I avoid conflicts with a particular WML pass for only some areas of the input file?</b></dt> 
<dd>Use the internal &quot;&lt;protect&gt;&quot; container tag which entirely protects its body from evaluation by any pass. To protect the body from evaluation by a particular pass only, you can use &quot;&lt;protect pass=N&gt;&quot;.</dd> 
<dt><b>P03: Is there a way to change pass order?</b></dt> 
<dd>Yes, since WML 1.7.3, you may change it with the <b>-p</b> flag. But you are warned this should be used by WML gurus only and for very particular reasons. For some internal reasons, processing will always stop after pass 9, even if you specify additional passes. This is a feature and is not subject to change on future releases.</dd> 
<dt><b>P04: Why shall I not change original pass order?</b></dt> 
<dd>WML has been designed to use passes in numerical order. This feature has a strong influence on how WML include files are written and there is no warranty these include files will still work when changing pass order.</dd>
</dl> <h3>QUESTIONS ABOUT INCLUDE FILES</h3>
<dl> 
<dt><b>I01: How can I install or activate my own include files?</b></dt> 
<dd>There are many ways, but the most elegant and useful way is the following: First create a directory named <i>$HOME</i><i>/.wml/</i> and then a directory named <i></i><i>$HOME</i><i>/.wml/home/</i> via  <pre>  $ cd $HOME
  $ mkdir .wml
  $ mkdir .wml/home
    </pre> <p>Then create a <i>$HOME</i><i>/.wmlrc</i> file with at least the following contents:</p>  <pre>  -I .wml
  -D HOME~.
    </pre> <p>Now just install your private include file <i>foo.tmpl</i> as <i>$HOME</i><i>/.wml/home/foo.tmpl</i> and you are automatically be able to use it via</p>  <pre>  #use tmpl::home::foo
    </pre> <p>from within any WML source.</p> </dd> 
<dt><b>I02: How can I overwrite the knowledge of the info-tag from wml::std:info?</b></dt> 
<dd>Because the &quot;&lt;info&gt;&quot; tag constructs its information out of &quot;WML_GEN_XXXX&quot; variables which theirself can be overwritten by the <b>-D</b> option, you can just do this in your <i>$HOME</i><i>/.wmlrc</i> file. For instance the authors <i></i><i>$HOME</i><i>/.wmlrc</i> file contains the following three lines:  <pre>  -D WML_GEN_REALNAME=&quot;Ralf S. Engelschall&quot;
  -D WML_GEN_USERNAME=rse
  -D WML_GEN_HOSTNAME=engelschall.com
    </pre> <p>The most important one here is &quot;WML_SRC_HOSTNAME&quot; for the construction of the email address. Because WML cannot know the email domainname we really have to help it here.</p> </dd> 
<dt><b>I03: How can I combine the gfont- with the href-tag?</b></dt> 
<dd>Just put the &quot;&lt;gfont&gt;&quot; tag directly into the &quot;name&quot; attribute of &quot;&lt;href&gt;&quot;:  <pre>  &lt;href name=&quot;&lt;gfont&gt;The Hyperlink Text&lt;/gfont&gt;&quot;
        url=&quot;http://...&quot;&gt;
    </pre> </dd> 
<dt><b>I04: How can I combine the gfont- with the rollover-tag?</b></dt> 
<dd>Use &quot;&lt;gfont&gt;&quot;'s &quot;notag&quot; in combination with its &quot;file&quot; attribute as follows:  <pre>  &lt;gfont file=button-n.gif bgcolor=&quot;#ffffff&quot; notag&gt;Text&lt;/gfont&gt;
  &lt;gfont file=button-o.gif bgcolor=&quot;#ccccff&quot; notag&gt;Text&lt;/gfont&gt;
  &lt;rollover src=button-n.gif oversrc=button-o.gif url=&quot;http://...&quot;&gt;
    </pre> </dd>
</dl> <h3>ERROR MESSAGES</h3>
<dl> 
<dt><b>E01: Cannot load </b><b>&quot;/tmp/wml...&quot;</b><b> for unprotection</b></dt> 
<dd>One pass did not produce any output. This message certainly indicates a WML's bug, and so should be reported.</dd> 
<dt><b>E02: ePerl:Error: Perl runtime error</b></dt> 
<dd>An error occurred during pass 3 (&quot;eperl&quot;). The contents of the standard error channel is printed and may contain useful information for debugging.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wml_intro</b>(7), <b>wml_tutorial</b>(7), <b>wml_tags</b>(7), <b>wml</b>(1), <b>wml::all</b>(3).</p>

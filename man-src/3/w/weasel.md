---
title: "Weasel(3)"
name: "weasel"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel/"
description: "Weasel – Perl's php/Mink-inspired abstracted web-driver framework"
---

<p>Weasel – Perl's php/Mink-inspired abstracted web-driver framework</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use Weasel;
  use Weasel::Session;
  use Weasel::Driver::Selenium2;
  my $weasel = Weasel-&gt;new(
       default_session =&gt; 'default',
       sessions =&gt; {
          default =&gt; Weasel::Session-&gt;new(
            driver =&gt; Weasel::Driver::Selenium2-&gt;new(%opts),
          ),
       });
  $weasel-&gt;session-&gt;get('http://localhost/index');</code></pre><h2>DESCRIPTION</h2>
<p>This module abstracts away the differences between the various web-driver protocols, like the Mink project does for PHP.</p>
<p>While heavily inspired by Mink, &quot;Weasel&quot; aims to improve over it by being extensible, providing not just access to the underlying browser, yet to provide building blocks for further development and abstraction.</p>
<p>Pherkin::Extension::Weasel provides integration with Test::BDD::Cucumber (aka pherkin), for BDD testing.</p>
<p>For the actual page interaction, this module needs a driver to be installed. Currently, that means Weasel::Driver::Selenium2. Other driver implementations, such as Sahi &lt;http://sahipro.com/&gt; can be independently developed and uploaded to CPAN, or contributed. (We welcome and encourage both!)</p> <h3>Differences with other frameworks</h3>
<dl> 
<dt>Mnemonics for element lookup patterns</dt> 
<dd>The central registry of xpath expressions to find common page elements helps to keep page access code clean. E.g. compare:  <pre>   use Weasel::FindExpanders::HTML;
   $session-&gt;page-&gt;find('*contains', text =&gt; 'Some text');
    </pre> <p>With</p>  <pre>   $session-&gt;page-&gt;find(&quot;.//*[contains(.,'Some text')]
                              [not(.//*[contains(.,'Some text')])]&quot;);
    </pre> <p>Multiple patterns can be registered for a single mnemonic, which will be concatenated to a single xpath expression to find the matching tags in a single driver query.</p> <p>Besides good performance, this has the benefit that the following</p>  <pre>   $session-&gt;page-&gt;find('*button', text =&gt; 'Click!');
    </pre> <p>can be easily extended to match Dojo toolkit's &lt;http://dojotoolkit.org/documentation/&gt; buttons, which on the HTML level don't contain visible button or input tags, simply by using the widget support set:</p>  <pre>   use Weasel::Widgets::Dojo;
    </pre> </dd> 
<dt>Widgets encapsulate specific behaviours</dt> 
<dd>All elements in &quot;Weasel&quot; are of the base type &quot;Weasel::Element&quot;, which encapsulates the regular element interactions (click, find children, etc). <p>While most elements will be represented by &quot;Weasel::Element&quot;, it's possible to implement other wrappers. These offer a logical extension point to implement tag-specific utility functions. E.g. &quot;Weasel::Widgets::HTML::Select&quot;, which adds the utility function &quot;select_option&quot;.</p> <p>These widgets also offer a good way to override default behaviours. One such case is the Dojo implementation of a 'select' element. This element replaces the select tag entirely and in contrast with the original, doesn't keep the options as child elements of the 'select'-replacing tag. By using the Dojo widget library</p>  <pre>   use Weasel::Widget::Dojo;
    </pre> <p>the lack of the parent/child relation between the the select and its options is transparently handled by overriding the widget's &quot;find&quot; and &quot;find_all&quot; methods.</p> </dd>
</dl> <h3>PageObject architecture pattern support</h3>
<p>The functionality to encapsulate behaviours in widgets, enables intuitive integration of the Page Object architectural pattern &lt;https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/&gt; for design of test code. This pattern allows reduction of test code due and separation of concerns between the functional test and the page interaction.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>KEYS</dt> 
<dd>Returns a reference to a hash with names of the keys in the hash keys and single-character strings containing the key codes as the values.</dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>default_session</dt> 
<dd>The name of the default session to return from &quot;session&quot;, in case no name argument is provided.</dd> 
<dt>sessions</dt> 
<dd>Holds the sessions registered with the &quot;Weasel&quot; instance.</dd>
</dl> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>session([$name [, $value]])</dt> 
<dd>Returns the session identified by $name. <p>If $value is specified, it's associated with the given $name.</p> </dd>
</dl> <h2>AUTHOR</h2>
<pre>  Erik Huelsmann
</pre> <h2>CONTRIBUTORS</h2>
<pre>  Erik Huelsmann
  Yves Lavoie
</pre> <h2>MAINTAINERS</h2>
<pre>  Erik Huelsmann
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> &lt;https://github.com/perl-weasel/weasel/issues&gt;</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>BUGS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> &lt;https://github.com/perl-weasel/weasel/issues&gt;</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> &lt;https://github.com/perl-weasel/weasel&gt;</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>

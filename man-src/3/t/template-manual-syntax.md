---
title: "Template::Manual::Syntax(3)"
name: "template-manual-syntax"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-syntax/"
description: "Template::Manual::Syntax – Directive syntax, structure and semantics"
---

<p>Template::Manual::Syntax – Directive syntax, structure and semantics</p> <h2>Tag Styles</h2>
<p>Template directives are embedded between start and end markers tags. By default these tag markers are &quot;[%&quot; and &quot;%]&quot;.</p>

<pre>    [% PROCESS header %]
    &lt;h1&gt;Hello World!&lt;/h1&gt;
    &lt;a href=&quot;[% page.next %]&quot;&gt;&lt;img src=&quot;[% icon.next %].gif&quot;&gt;&lt;/a&gt;
    [% PROCESS footer %]
</pre>
<p>You can change the tag characters using the &quot;START_TAG&quot;, &quot;END_TAG&quot; and &quot;TAG_STYLE&quot; configuration options. You can also use the &quot;TAGS&quot; directive to define a new tag style for the current template file.</p>
<p>You can also set the &quot;INTERPOLATE&quot; option to allow simple variable references to be embedded directly in templates, prefixed by a &quot;$&quot;.</p>

<pre>    # INTERPOLATE = 0
    &lt;td&gt;[% name %]&lt;/td&gt;
    &lt;td&gt;[% email %]&lt;/td&gt;
    # INTERPOLATE = 1
    &lt;td&gt;$name&lt;/td&gt;
    &lt;td&gt;$email&lt;/td&gt;
</pre>
<p>Directives may be embedded anywhere in a line of text and can be split across several lines. Insignificant whitespace is generally ignored within the directive.</p>

<pre>    [% INCLUDE header
         title = 'Hello World'
         bgcol = '#ffffff'
    %]
    [%INCLUDE menu align='right'%]
    Name: [% name %]  ([%id%])
</pre> <h2>Outline Tags</h2>
<p>As of version 2.26, the Template Toolkit supports &quot;outline&quot; tags. These have a designated marker at the start of a line (&quot;%%&quot; by default) and continue to the end of a line. The newline character at the end of the line is discarded (aka &quot;chomped&quot;).</p>
<p>So rather than writing something like this:</p>

<pre>    [% IF some.list.size -%]
      &lt;ul&gt;
    [%   FOREACH item IN some.list -%]
        &lt;li&gt;[% item.html %]&lt;/li&gt;
    [%   END -%]
      &lt;/ul&gt;
    [% END -%]
</pre>
<p>You can write it like this instead:</p>

<pre>    %% IF some.list.size
      &lt;ul&gt;
    %%   FOREACH item IN some.list
        &lt;li&gt;[% item.html %]&lt;/li&gt;
    %%   END
      &lt;/ul&gt;
    %% END
</pre>
<p>Outline tags aren't enabled by default. There are a numbers of ways you can enable them. The first is to use the &quot;TAGS&quot; directive to set the tag style to &quot;outline&quot; in any templates where you want to use them. This will enable outline tags from that point on.</p>

<pre>    [% TAGS outline -%]
    %% INCLUDE header
</pre>
<p>You can set the &quot;TAGS&quot; back to the &quot;default&quot; value at some point later in the template if you want to disable them:</p>

<pre>    [% TAGS default -%]
</pre>
<p>You can set the &quot;TAG_STYLE&quot; configuration option if you want then enabled in all templates by default. You can always use the &quot;[% TAGS default %]&quot; directive to disable them in any templates or parts of templates if necessary.</p>

<pre>    my $tt = Template-&gt;new({
        TAG_STYLE =&gt; 'outline',
    });
</pre>
<p>The &quot;OUTLINE_TAG&quot; option allows you to set the outline tag marker to something else if you're not a fan of percent signs. Setting this option will automatically enable outline tags.</p>

<pre>    my $tt = Template-&gt;new({
        OUTLINE_TAG =&gt; '&gt;&gt;',
    });
</pre>
<p>You can also use the &quot;TAGS&quot; directive to define your own custom tags (start, end and now optionally, outline) for a template or part of a template.</p>

<pre>    [% TAGS &lt;* *&gt; &gt;&gt; %]
    &gt;&gt; INCLUDE header       # outline tag
    Hello &lt;* name *&gt;        # inline tag
</pre>
<p>If you only specify a start and end tag then outline tags will be disabled.</p>

<pre>    [% TAGS &lt;* *&gt; %]        # no outline tags
</pre> <h2>Comments</h2>
<p>The &quot;#&quot; character is used to indicate comments within a directive. When placed immediately inside the opening directive tag, it causes the entire directive to be ignored.</p>

<pre>    [%# this entire directive is ignored no
        matter how many lines it wraps onto
    %]
</pre>
<p>In any other position, it causes the remainder of the current line to be treated as a comment.</p>

<pre>    [% # this is a comment
       theta = 20      # so is this
       rho   = 30      # &lt;aol&gt;me too!&lt;/aol&gt;
    %]
</pre> <h2>Chomping Whitespace</h2>
<p>You can add &quot;-&quot; or &quot;+&quot; to the immediate start or end of a directive tag to control the whitespace chomping options. See the &quot;PRE_CHOMP&quot; and &quot;POST_CHOMP&quot; options for further details.</p>

<pre>    [% BLOCK foo -%]    # remove trailing newline
    This is block foo
    [%- END %]          # remove leading newline
</pre> <h2>Implicit Directives: GET and SET</h2>
<p>The simplest directives are &quot;GET&quot; and &quot;SET&quot; which retrieve and update variable values respectively. The &quot;GET&quot; and &quot;SET&quot; keywords are actually optional as the parser is smart enough to see them for what they really are (but note the caveat below on using side-effect notation). Thus, you'll generally see:</p>

<pre>    [% SET foo = 10 %]
    [% GET foo %]
</pre>
<p>written as:</p>

<pre>    [% foo = 10 %]
    [% foo %]
</pre>
<p>You can also express simple logical statements as implicit &quot;GET&quot; directives:</p>

<pre>    [% title or template.title or 'Default Title' %]
    [% mode == 'graphics' ? &quot;Graphics Mode Enabled&quot; : &quot;Text Mode&quot; %]
</pre>
<p>All other directives should start with a keyword specified in UPPER CASE (but see the &quot;ANYCASE&quot; option). All directives keywords are in UPPER CASE to make them visually distinctive and to distinguish them from variables of the same name but different case. It is perfectly valid, for example, to define a variable called &quot;stop&quot; which is entirely separate from the &quot;STOP&quot; directive.</p>

<pre>    [% stop = 'Clackett Lane Bus Depot' %]
    The bus will next stop at [% stop %]    # variable
    [% STOP %]                              # directive
</pre> <h2>Block Directives</h2>
<p>Directives such as &quot;FOREACH&quot;, &quot;WHILE&quot;, &quot;BLOCK&quot;, &quot;FILTER&quot;, etc., mark the start of a block which may contain text or other directives up to the matching &quot;END&quot; directive. Blocks may be nested indefinitely. The &quot;IF&quot;, &quot;UNLESS&quot;, &quot;ELSIF&quot; and &quot;ELSE&quot; directives also define blocks and may be grouped together in the usual manner.</p>

<pre>    [% FOREACH item = [ 'foo' 'bar' 'baz' ] %]
       * Item: [% item %]
    [% END %]
    [% BLOCK footer %]
       Copyright 2000 [% me %]
       [% INCLUDE company/logo %]
    [% END %]
    [% IF foo %]
       [% FOREACH thing = foo.things %]
          [% thing %]
       [% END %]
    [% ELSIF bar %]
       [% INCLUDE barinfo %]
    [% ELSE %]
       do nothing...
    [% END %]
</pre>
<p>Block directives can also be used in a convenient side-effect notation.</p>

<pre>    [% INCLUDE userinfo FOREACH user = userlist %]
    [% INCLUDE debugtxt msg=&quot;file: $error.info&quot;
         IF debugging %]
    [% &quot;Danger Will Robinson&quot; IF atrisk %]
</pre>
<p>versus:</p>

<pre>    [% FOREACH user = userlist %]
       [% INCLUDE userinfo %]
    [% END %]
    [% IF debugging %]
       [% INCLUDE debugtxt msg=&quot;file: $error.info&quot; %]
    [% END %]
    [% IF atrisk %]
    Danger Will Robinson
    [% END %]
</pre> <h2>Capturing Block Output</h2>
<p>The output of a directive can be captured by simply assigning the directive to a variable.</p>

<pre>    [% headtext = PROCESS header title=&quot;Hello World&quot; %]
    [% people = PROCESS userinfo FOREACH user = userlist %]
</pre>
<p>This can be used in conjunction with the &quot;BLOCK&quot; directive for defining large blocks of text or other content.</p>

<pre>    [% poem = BLOCK %]
       The boy stood on the burning deck,
       His fleece was white as snow.
       A rolling stone gathers no moss,
       And Keith is sure to follow.
    [% END %]
</pre>
<p>Note one important caveat of using this syntax in conjunction with side-effect notation. The following directive does not behave as might be expected:</p>

<pre>    [% var = 'value' IF some_condition %]   # does not work
</pre>
<p>In this case, the directive is interpreted as (spacing added for clarity)</p>

<pre>    [% var = IF some_condition %]
       value
    [% END %]
</pre>
<p>rather than</p>

<pre>    [% IF some_condition %]
       [% var = 'value' %]
    [% END %]
</pre>
<p>The variable is assigned the output of the &quot;IF&quot; block which returns 'value' if true, but nothing if false. In other words, the following directive will always cause 'var' to be cleared.</p>

<pre>    [% var = 'value' IF 0 %]
</pre>
<p>To achieve the expected behaviour, the directive should be written as:</p>

<pre>    [% SET var = 'value' IF some_condition %]
</pre> <h2>Chaining Filters</h2>
<p>Multiple &quot;FILTER&quot; directives can be chained together in sequence. They are called in the order defined, piping the output of one into the input of the next.</p>

<pre>    [% PROCESS somefile FILTER truncate(100) FILTER html %]
</pre>
<p>The pipe character, &quot;|&quot;, can also be used as an alias for &quot;FILTER&quot;.</p>

<pre>    [% PROCESS somefile | truncate(100) | html %]
</pre> <h2>Multiple Directive Blocks</h2>
<p>Multiple directives can be included within a single tag when delimited by semi-colons. Note however that the &quot;TAGS&quot; directive must always be specified in a tag by itself.</p>

<pre>    [% IF title;
          INCLUDE header;
       ELSE;
          INCLUDE other/header  title=&quot;Some Other Title&quot;;
       END
    %]
</pre>
<p>versus</p>

<pre>    [% IF title %]
       [% INCLUDE header %]
    [% ELSE %]
       [% INCLUDE other/header  title=&quot;Some Other Title&quot; %]
    [% END %]
</pre>

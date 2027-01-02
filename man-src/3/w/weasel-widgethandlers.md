---
title: "Weasel::WidgetHandlers(3)"
name: "weasel-widgethandlers"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-widgethandlers/"
description: "Weasel::WidgetHandlers – Mapping elements to widget handlers"
---

<p>Weasel::WidgetHandlers – Mapping elements to widget handlers</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use Weasel::WidgetHandlers qw( register_widget_handler );
  register_widget_handler(
    'Weasel::Widgets::HTML::Radio', # Perl class handler
    'HTML',                         # Widget group
    tag_name =&gt; 'input',
    attributes =&gt; {
       type =&gt; 'radio',
    });
  register_widget_handler(
    'Weasel::Widgets::Dojo::FilteringSelect',
    'Dojo',
    tag_name =&gt; 'span',
    classes =&gt; ['dijitFilteringSelect'],
    attributes =&gt; {
       role =&gt; 'presentation',
       ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>Widget handlers map HTML elements to Perl class instances based on the HTML tag and its attributes. The Perl class can be used to encapsulate interaction with the HTML element and its children, abstracting HTML DOM interactions into functional behaviours.</p>
<p>A widget may itself be composed of one or more child-widget. Eg, a form could be composed of several input fields and a button, all mapped to widgets to handle the interactions with the specific element type.</p>
<p>Classes can be developed and handlers registered for widgets which perform the same behaviours as basic HTML widgets, like the &quot;select&quot; tag; eg., a Dojo Toolkit, Vue or React widgets could be mapped to specific classes which encapsulate the DOM interactions required to make these widgets transparent to the Perl code which is interacting with them. An example of a widget mimicing to be a &quot;select&quot; tag is Weasel::Widgets::Dojo::Select.</p>  <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>register_widget_handler($handler_class_name, $group_name, %conditions)</dt> 
<dd>Registers $handler_class_name to be the instantiated widget returned for an element matching %conditions into $group_name. <p>&quot;Weasel::Session&quot; can select a subset of widgets to be applicable to that session by adding a subset of available groups to that session.</p> </dd> 
<dt>best_match_handler_class($driver, $_id, $groups)</dt> 
<dd>Returns the best matching handler's class name, within the groups listed in the arrayref $groups, or &quot;undef&quot; in case of no match. <p>When $groups is undef, all registered handlers will be searched.</p> <p>When multiple handlers are considered &quot;best match&quot;, the one last added to the group last mentioned in $groups is selected.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Erik Huelsmann</p> <h2>CONTRIBUTORS</h2>
<p>Erik Huelsmann Yves Lavoie</p> <h2>MAINTAINERS</h2>
<p>Erik Huelsmann</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>

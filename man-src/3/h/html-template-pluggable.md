---
title: "HTML::Template::Pluggable(3)"
name: "html-template-pluggable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-pluggable/"
description: "HTML::Template::Pluggable – Extends HTML::Template with plugin support"
---

<p>HTML::Template::Pluggable – Extends HTML::Template with plugin support</p> <h2>SYNOPSIS</h2>
<p>Just use this module instead of HTML::Template, then use any plugins, and go on with life.</p><pre><code> use HTML::Template::Pluggable;
 use HTML::Template::Plugin::Dot;
 # Everything works the same, except for functionality that plugins add. 
 my $t = HTML::Template::Pluggable-&gt;new();</code></pre><h2>THE GOAL</h2>
<p>Ideally we'd like to see this functionality merged into HTML::Template, and turn this into a null sub-class.</p> <h2>STATUS</h2>
<p>The design of the plugin system is still in progress. Right now we have just two triggers, in param and output. The name and function of this may change, and we would like to add triggers in <b>new()</b> and other methods when the need arises.</p>
<p>All we promise for now is to keep HTML::Template::Plugin::Dot compatible. Please get in touch if you have suggestions with feedback on designing the plugin system if you would like to contribute.</p> <h2>WRITING PLUGINS</h2>
<p>HTML::Template offers a plugin system which allows developers to extend the functionality in significant ways without creating a creating a sub-class, which might be impossible to use in combination with another sub-class extension.</p>
<p>Currently, two triggers have been made available to alter how the values of TMPL_VARs are set. If more hooks are needed to implement your own plugin idea, it may be feasible to add them-- check the FAQ then ask about it on the list.</p>
<p>Class::Trigger is used to provide plugins. Basically, you can just:</p>

<pre>    HTML::Template-&gt;add_trigger('middle_param', \&amp;trigger);
</pre>
<p>A good place to add one is in your plugin's &quot;import&quot; subroutine:</p>

<pre>    package HTML::Template::Plugin::MyPlugin;
    use base 'Exporter';
    sub import {
        HTML::Template-&gt;add_trigger('middle_param', \&amp;dot_notation);
        goto &amp;Exporter::import;
    }
</pre> <h3>TRIGGER LOCATIONS</h3>
<dl> 
<dt>param</dt> 
<dd>We have added one trigger location to this method, named &quot;middle_param&quot;.  <pre>   # in a Plugin's import() routine. 
   HTML::Template-&gt;add_trigger('middle_param',   \&amp;_set_tmpl_var_with_dot  );
    </pre> <p>This sets a callback which is executed in <b>param()</b> with all of the same arguments. It is only useful for altering how /setting/ params works. The logic to read a param is unaffected.</p> <p>It can set any TMPL_VAR values before the normal param logic kicks in. To do this, &quot;$self-&gt;{param_map}&quot; is modified as can be seen from source in <b>HTML::Template::param()</b>. However, it must obey the following convention of setting $self-&gt;{param_map_done}{$param_name} for each param that is set. $param_name would be a key from &quot;$self-&gt;{param_map}&quot;. This notifies the other plugins and the core <b>param()</b> routine to skip trying to set this value. $self-&gt;{param_map_done} is reset with each call to <b>param()</b>, so that like with a hash, you have the option to reset a param later with the same name.</p> </dd> 
<dt>output</dt> 
<dd>One trigger location here: &quot;before_output&quot;.  <pre>   HTML::Template-&gt;add_trigger('before_output',   \&amp;_last_chance_params  );
    </pre> <p>This sets a callback which is executed right before output is generated.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd>HTML::Template::Plugin::Dot - Add Template Toolkit's magic dot notation to HTML::Template.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Stosberg, &quot;&lt;mark@summersault.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-template-pluggable@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>Copyright &amp; License</h2>
<p>Copyright 2006 Mark Stosberg, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

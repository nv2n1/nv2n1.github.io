---
title: "Perl::Critic::Policy::Compatibility::Gtk2Constants(3)"
name: "perl-critic-policy-compatibility-gtk2constants"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-compatibility-gtk2constants/"
description: "Perl::Critic::Policy::Compatibility::Gtk2Constants – new enough Gtk2 version for its constants"
---

<p>Perl::Critic::Policy::Compatibility::Gtk2Constants – new enough Gtk2 version for its constants</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It requires that if you use certain constant subs from &quot;Gtk2&quot; and &quot;Glib&quot; then you must explicitly have a &quot;use&quot; of a high enough version of those modules.</p>

<pre>    use Gtk2 1.160;
    ... return Gtk2::EVENT_PROPAGATE;  # bad
    use Gtk2 1.200 ':constants';
    ... return GDK_CURRENT_TIME;       # good
</pre>
<p>The following &quot;Gtk2&quot; constants are checked,</p>

<pre>    GTK_PRIORITY_RESIZE       # new in Gtk2 1.200 (devel 1.190)
    GDK_PRIORITY_EVENTS
    GDK_PRIORITY_REDRAW
    GDK_CURRENT_TIME
    EVENT_PROPAGATE           # new in Gtk2 1.220 (devel 1.210)
    EVENT_STOP
    GTK_PATH_PRIO_LOWEST      # new in Gtk2 1.220 (devel 1.211)
    GTK_PATH_PRIO_GTK
    GTK_PATH_PRIO_APPLICATION
    GTK_PATH_PRIO_THEME
    GTK_PATH_PRIO_RC
    GTK_PATH_PRIO_HIGHEST
</pre>
<p>and the following &quot;Glib&quot; constants</p>

<pre>    SOURCE_CONTINUE           # new in Glib 1.220 (devel 1.210)
    SOURCE_REMOVE
</pre>
<p>The idea is to keep you from using the constants without a new enough &quot;Gtk2&quot; or &quot;Glib&quot;. Of course there's a huge number of other things you might do that also require a new enough version, but these constants tripped me up a few times.</p>
<p>The exact version numbers above and demanded are development versions. You're probably best off rounding up to a &quot;stable&quot; one like 1.200 or 1.220.</p>
<p>As always if you don't care about this and in particular if for instance you only ever use Gtk2 1.220 or higher anyway then you can disable &quot;Gtk2Constants&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Compatibility::Gtk2Constants]
</pre> <h3>Constant Forms</h3>
<p>Constants are recognised as any of for instance</p>

<pre>    EVENT_PROPAGATE
    Gtk2::EVENT_PROPAGATE
    Gtk2-&gt;EVENT_PROPAGATE
    &amp;EVENT_PROPAGATE
    &amp;Gtk2::EVENT_PROPAGATE
</pre>
<p>When there's a class name given it's checked, so that other uses of say &quot;EVENT_PROPAGATE&quot; aren't picked up.</p>

<pre>    Some::Other::Thing::EVENT_PROPAGATE      # ok
    Some::Other::Thing-&gt;EVENT_PROPAGATE      # ok
    &amp;Some::Other::Thing::EVENT_PROPAGATE     # ok
</pre>
<p>When there's no class name, then it's only assumed to be Gtk2 or Glib when the respective module has been included.</p>

<pre>    use Something::Else;
    EVENT_PROPAGATE           # ok
    use Gtk2 ':constants';
    EVENT_PROPAGATE           # bad
</pre>
<p>In the latter form there's no check for &quot;:constants&quot; or explicit import in the &quot;use&quot;, it's assumed that if you've used Gtk2 then &quot;EVENT_PROPAGATE&quot; means that one no matter how the imports might be arranged.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Gtk2, Glib</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

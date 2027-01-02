---
title: "Curses::UI::Searchable(3)"
name: "curses-ui-searchable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-searchable/"
description: "Curses::UI::Searchable – Add 'less'-like search abilities to a widget"
---

<p>Curses::UI::Searchable – Add 'less'-like search abilities to a widget</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Searchable - base class
</pre> <h2>SYNOPSIS</h2>
<pre><code>    package MyWidget;
    use Curses::UI::Searchable;
    use vars qw(@ISA);
    @ISA = qw(Curses::UI::Searchable);
    ....
    sub new () {
        # Create class instance $this.
        ....
        $this-&gt;set_routine('search-forward', \&amp;search_forward);
        $this-&gt;set_binding('search-forward', '/');
        $this-&gt;set_routine('search-backward', \&amp;search_backward);
        $this-&gt;set_binding('search-backward', '?');
    }
    sub layout_content() {
        my $this = shift;
        # Layout your widget's content.
        ....
        return $this;
    }
    sub number_of_lines() {
        my $this = shift;
        # Return the number of lines in
        # the widget's content.
        return ....
    }
    sub getline_at_ypos($;) {
        my $this = shift;
        my $ypos = shift; 
        # Return the content on the line 
        # where ypos = $ypos
        return ....
    }</code></pre><h2>DESCRIPTION</h2>
<p>Using Curses::UI::Searchable, you can add 'less'-like search capabilities to your widget.</p>
<p>To make your widget searchable using this class, your widget should meet the following requirements:</p>
<ul> <li><b>make it a descendant of Curses::UI::Searchable</b> <p>All methods for searching are in Curses::UI::Searchable. By making your class a descendant of this class, these methods are automatically inherited.</p> </li> <li><b>-ypos data member</b> <p>The current vertical position in the widget should be identified by $this-&gt;{-ypos}. This y-position is the index of the line of content. Here's an example for a Listbox widget.</p>  <pre> -ypos
   |
   v
       +------+
   0   |One   |
   1   |Two   |
   2   |Three |
       +------+
    </pre> </li> <li><b>method: number_of_lines ( )</b> <p>Your widget class should have a method <b>number_of_lines</b>, which returns the total number of lines in the widget's content. So in the example above, this method would return the value 3.</p> </li> <li><b>method: getline_at_ypos ( YPOS )</b> <p>Your widget class should have a method <b>getline_at_ypos</b>, which returns the line of content at -ypos YPOS. So in the example above, this method would return the value &quot;Two&quot; for YPOS = 1.</p> </li> <li><b>method: layout_content ( )</b> <p>The search routines will set the -ypos of your widget if a match is found for the given search string. Your <b>layout_content</b> routine should make sure that the line of content at -ypos will be made visible if the <b>draw</b> method is called.</p> </li> <li><b>method: draw ( )</b> <p>If the search routines find a match, $this-&gt;{-search_highlight} will be set to the -ypos for the line on which the match was found. If no match was found $this-&gt;{-search_highlight} will be undefined. If you want a matching line to be highlighted, in your widget, you can use this data member to do so (an example of a widget that uses this option is the Curses::UI::TextViewer widget).</p> </li> <li><b>bindings for searchroutines</b> <p>There are two search routines. These are <b>search_forward</b> and <b>search_backward</b>. These have to be called in order to display the search prompt. The best way to do this is by creating bindings for them. Here's an example which will make '/' a forward search and '?' a backward search:</p>  <pre>    $this-&gt;set_routine('search-forward'  , \&amp;search_forward);
    $this-&gt;set_binding('search-forward'  , '/');
    $this-&gt;set_routine('search-backward' , \&amp;search_backward);
    $this-&gt;set_binding('search-backward' , '?');
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>

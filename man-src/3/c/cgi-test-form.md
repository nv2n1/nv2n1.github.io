---
title: "CGI::Test::Form(3)"
name: "cgi-test-form"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-form/"
description: "CGI::Test::Form – Querying interface to CGI form widgets"
---

<p>CGI::Test::Form – Querying interface to CGI form widgets</p> <h2>SYNOPSIS</h2>
<pre><code> my $form = $page-&gt;forms-&gt;[0];       # first form in CGI::Test::Page
 #
 # Querying interface, to access form widgets
 #
 my @buttons = $form-&gt;button_list;   # -&gt;buttons would give list ref
 my $radio_listref = $form-&gt;radios;  # -&gt;radios_list would give list
 my $passwd_widget = $form-&gt;input_by_name("password");
 my ($login, $passwd) = $form-&gt;input_by_name(qw(login password));
 my @menus = $form-&gt;widgets_matching(sub { $_[0]-&gt;is_menu });
 my @menus = $form-&gt;menu_list;       # same as line above
 my $rg = $form-&gt;radio_groups;       # a CGI::Test::Form::Group or undef
 #
 # &lt;FORM&gt; attributes, as defined by HTML 4.0
 #
 my $encoding = $form-&gt;enctype;
 my $action = $form-&gt;action;
 my $method = $form-&gt;method;
 my $name = $form-&gt;name;
 my $accept = $form-&gt;accept;
 my $accept_charset = $form-&gt;accept_charset;
 #
 # Miscellaneous
 #
 # Low-level, direct calls normally not needed
 $form-&gt;reset;
 my $new_page = $form-&gt;submit;
 # Very low-level access
 my $html_tree = $form-&gt;tree;        # HTML::Element form tree
 my $page = $form-&gt;page;             # Page containing this form
 #
 # Garbage collection -- needed to break circular references
 #
 $form-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CGI::Test::Form&quot; class provides an interface to the content of the CGI forms. Instances are automatically created by &quot;CGI::Test&quot; when it analyzes an HTML output from a GET/POST request and encounters such beasts.</p>
<p>This class is really the basis of the &quot;CGI::Test&quot; testing abilities: it provides the necessary routines to query the CGI widgets present in the form: buttons, input areas, menus, etc... Queries can be made by type, and by name. There is also an interface to specifically access groupped widgets like checkboxes and radio buttons.</p>
<p>All widgets returned by the queries are polymorphic objects, heirs of &quot;CGI::Test::Form::Widget&quot;. If the querying interface can be compared to the human eye, enabling you to locate a particular graphical item on the browser screen, the widget interface can be compared to the mouse and keyboard, allowing you to interact with the located graphical components. Please refer to CGI::Test::Form::Widget for interaction details.</p>
<p>Apart from the widget querying interface, this class also offers a few services to other &quot;CGI::Test&quot; components, like handling of <i>reset</i> and <i>submit</i> actions, which need not be used directly in practice.</p>
<p>Finally, it provides inspection of the &lt;FORM&gt; tag attributes (encoding type, action, etc...) and, if you really need it, to the HTML tree of the all &lt;FORM&gt; content. This interface is based on the &quot;HTML::Element&quot; class, which represents a tree node. The tree is shared with other &quot;CGI::Test&quot; components, it is not a private copy. See HTML::Element if you are not already familiar with it.</p>
<p>If memory is a problem, you must be aware that circular references are used almost everywhere within &quot;CGI::Test&quot;. Because Perl's garbage collector cannot reclaim objects that are part of such a reference loop, you must explicitely call the <i>delete</i> method on &quot;CGI::Test::Form&quot;. Simply forgetting about the reference to that object is not enough. Don't bother with it if your regression test scripts die quickly.</p> <h2>INTERFACE</h2>
<p>The interface is mostly a querying interface. Most of the routines return widget objects, via lists or list references. See CGI::Test::Form::Widget for details about the interface provided by widget objects, and the classification.</p>
<p>The order of the widgets returned lists is the same as the order the widgets appear in the HTML representation.</p> <h3>Type Querying Interface</h3>
<p>There are two groups or routines: one group returns expanded lists, the other returns list references. They are listed in the table below.</p>
<p>The <i>Item Polymorphic Type</i> column refers to the polymorphic dynamic type of items held within the list: each item is guaranteed to at least be of that type, but can be a descendant. Types are listed in the abridged form, and you have to prepend the string &quot;CGI::Test::Form::&quot; in front of them to get the real type.</p>

<pre> Expanded List  List Reference  Item Polymorphic Type
 -------------  --------------  ----------------------
 button_list    buttons         Widget::Button
 checkbox_list  checkboxes      Widget::Box::Check
 hidden_list    hidden          Widget::Hidden
 input_list     inputs          Widget::Input
 menu_list      menus           Widget::Menu
 radio_list     radios          Widget::Box::Radio
 submit_list    submits         Widget::Button::Submit
 widget_list    widgets         Widget
</pre>
<p>For instance:</p>

<pre>    my @widgets = @{$form-&gt;widgets};     # heavy style
    my @widgets = $form-&gt;widget_list;    # light style
</pre>
<p>A given widget may appear in several lists, i.e.the above do not form a partition over the widget set. For instance, a submit button would appear in the &quot;widget_list&quot; (which lists <i>all</i> widgets), in the &quot;button_list&quot; and in the &quot;submit_list&quot;.</p> <h3>Name Querying Interface</h3>
<p>Those routine take a name or a list of names, and return the widgets whose parameter name is <b>exactly</b> the given name (string comparison). You may query all widgets, or a particular class, like all buttons, or all input fields.</p>
<p>There are two groups of routines:</p>
<ul> <li>One group allows for multiple name queries, and returns a list of widgets, one entry for each listed name. Some widgets like radio buttons may have multiple instances bearing the same name, and in that case only one is returned. When querying for one name, you are allowed to use scalar context:  <pre>    my  @hidden   = $form-&gt;hidden_by_name(&quot;foo&quot;, &quot;bar&quot;);
    my ($context) = $form-&gt;hidden_by_name(&quot;context&quot;);
    my  $context  = $form-&gt;hidden_by_name(&quot;context&quot;);
    </pre> <p>When no widget (of that particular type) bearing the requested name is found, &quot;undef&quot; is returned for that particular slot, so don't blindly make method calls on each returned value.</p> <p>We shall call that group of query routines the <b>by-name</b> group.</p> </li> <li>The other group allows for a single name query, but returns a list of all the widgets (of some particular type when not querying the whole widget list) bearing that name.  <pre>    my @hidden = $form-&gt;hidden_named(&quot;foo&quot;);
    </pre> <p>Don't assume that only radios and checkboxes can have multiple instances bearing the same name.</p> <p>We shall call that group of query routines the <b>all-named</b> group.</p> </li>
</ul>
<p>The available routines are listed in the table below. Note that <i>by-name</i> queries are singular, because there is at most one returned widget per name asked, whereas <i>all-named</i> queries are plural, where possible.</p>
<p>The <i>Item Polymorphic Type</i> column refers to the polymorphic dynamic type of items held within the list: each defined item is guaranteed to at least be of that type, but can be a descendant. Types are listed in the abridged form, and you have to prepend the string &quot;CGI::Test::Form::&quot; in front of them to get the real type.</p>

<pre> By-Name Queries   All-Named Queries  Item Polymorphic Type
 ----------------  -----------------  ----------------------
 button_by_name    buttons_named      Widget::Button
 checkbox_by_name  checkboxes_named   Widget::Box::Check
 hidden_by_name    hidden_named       Widget::Hidden
 input_by_name     inputs_named       Widget::Input
 menu_by_name      menus_named        Widget::Menu
 radio_by_name     radios_named       Widget::Box::Radio
 submit_by_name    submits_named      Widget::Button::Submit
 widget_by_name    widgets_named      Widget
</pre> <h3>Match Querying Interface</h3>
<p>This is a general interface, which invokes a matching callback on each widget of a particular category. The signature of the matching routines is:</p>

<pre>    my @matching = $form-&gt;widgets_matching(sub {code}, $arg);
</pre>
<p>and the callback is invoked as:</p>

<pre>    callback($widget, $arg);
</pre>
<p>A widget is kept if, and only if, the callback returns true. Be sure to write your callback so that is only uses calls that apply to the particular widget. When you know you're matching on menu widgets, you can call menu-specific features, but should you use that same callback for buttons, you would get a runtime error.</p>
<p>Each matching routine returns a list of matching widgets. Using the $arg parameter is optional, and should be avoided unless you have no other choice, so as to be as stateless as possible.</p>
<p>The following table lists the available matching routines, along with the polymorphic widget type to be expected in the callback. As usual, you must prepend the string &quot;CGI::Test::Form::&quot; to get the real type.</p>

<pre> Matching Routine     Item Polymorphic Type
 -------------------  ---------------------
 buttons_matching     Widget::Button
 checkboxes_matching  Widget::Box::Check
 hidden_matching      Widget::Hidden
 inputs_matching      Widget::Input
 menus_matching       Widget::Menu
 radios_matching      Widget::Box::Radio
 submits_matching     Widget::Button::Submit
 widgets_matching     Widget
</pre>
<p>For instance:</p>

<pre>    my @menus = $form-&gt;widgets_matching(sub { $_[0]-&gt;is_menu });
    my @color = $form-&gt;widgets_matching(
        sub { $_[0]-&gt;is_menu &amp;&amp; $_[0]-&gt;name eq &quot;color&quot; }
    );
</pre>
<p>is an inefficient way of saying:</p>

<pre>    my @menus = $form-&gt;menu_list;
    my @color = $form-&gt;menus_matching(sub { $_[0]-&gt;name eq &quot;color&quot; });
</pre>
<p>and the latter can further be rewritten as:</p>

<pre>    my @color = $form-&gt;menus_named(&quot;color&quot;);
</pre> <h3>Form Interface</h3>
<p>This provides an interface to get at the attributes of the &lt;FORM&gt; tag. For instance:</p>

<pre>    my $enctype = $form-&gt;enctype;
</pre>
<p>to get at the encoding type of that particular form. The following attributes are available:</p>

<pre>    accept
    accept_charset
    action
    enctype
    method
    name
</pre>
<p>as defined by HTML 4.0.</p> <h3>Group Querying Interface</h3>
<p>There are two kinds of widgets that are architecturally groupped, meaning more that one instance of that widget can bear the same name: radio buttons and checkboxes (although you may have a single standalone checkbox).</p>
<p>All radio buttons and checkboxes defined in a form are automatically inserted into a group of their own, which is an instance of the &quot;CGI::Test::Form::Group&quot; class. This class contains all the defined groups for a particular kind. The routines:</p>

<pre>    checkbox_groups
    radio_groups
</pre>
<p>give you access to the &quot;CGI::Test::Form::Group&quot; container. Both routines may return &quot;undef&quot; when there is no checkbox or radio button in the form. See CGI::Test::Form::Group for its querying interface.</p> <h3>Memory Cleanup</h3>
<p>You <b>must</b> call the <i>delete</i> method to break the circular references if you wish to dispose of the object.</p> <h3>Internal Interface</h3>
<p>The following routines are available internally:</p>
<dl> 
<dt>reset</dt> 
<dd>Reset the form state, restoring all the controls to the value they had upon entry.</dd> 
<dt>submit</dt> 
<dd>Submit the form, returning a &quot;CGI::Test::Page&quot; reply.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test</b>(3), <b>CGI::Test::Form::Widget</b>(3), <b>CGI::Test::Form::Group</b>(3), <b>CGI::Test::Page</b>(3), <b>HTML::Element</b>(3).</p>

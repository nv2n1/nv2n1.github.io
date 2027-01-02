---
title: "CGI::FormBuilder::Multi(3)"
name: "cgi-formbuilder-multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-multi/"
description: "CGI::FormBuilder::Multi – Create multi-page FormBuilder forms"
---

<p>CGI::FormBuilder::Multi – Create multi-page FormBuilder forms</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::FormBuilder::Multi;
    use CGI::Session;   # or something similar
    # Top-level "meta-form"
    my $multi = CGI::FormBuilder::Multi-&gt;new(
        # form 1 options
        { fields   =&gt; [qw(name email daytime_phone evening_phone)],
          title    =&gt; 'Basic Info',
          template =&gt; 'page1.tmpl',
          validate =&gt; { name =&gt; 'NAME', email =&gt; 'EMAIL' },
          required =&gt; [qw(name email daytime_phone)],
        },
        # form 2 options
        { fields   =&gt; [qw(billing_name billing_card billing_exp
                          billing_address billing_city billing_state
                          billing_zip billing_phone)],
          title    =&gt; 'Billing',
          template =&gt; 'page2.tmpl',
          required =&gt; 'ALL',
        },
        # form 3 options
        { fields   =&gt; [qw(same_as_billing shipping_address
                          shipping_city shipping_state shipping_zip)],
          title    =&gt; 'Shipping',
          template =&gt; 'page3.tmpl',
          required =&gt; 'ALL',
        },
        # a couple options specific to this module
        navbar =&gt; 1,
        # remaining options (not in hashrefs) apply to all forms
        header =&gt; 1,
        method =&gt; 'POST',
        submit =&gt; 'Continue',
        values =&gt; $dbi_hashref_query,
    );
    # Get current page's form
    my $form = $multi-&gt;form;
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # Retrieve session id
        my $sid = $form-&gt;sessionid;
        # Initialize session
        my $session = CGI::Session-&gt;new("driver:File", $sid, {Directory=&gt;'/tmp'});
        # Automatically store updated data in session
        $session-&gt;save_param($form);
        # last page?
        if ($multi-&gt;page == $multi-&gt;pages) {
            print $form-&gt;confirm;
            exit;
        }
        # Still here, goto next page
        $multi-&gt;page++;
        # And re-get form (no "my" on $form!)
        $form = $multi-&gt;form;
        # Make sure it has the right sessionid
        $form-&gt;sessionid($session-&gt;id);
        # on page 3 we have special field handling
        if ($multi-&gt;page == 3) {
            $form-&gt;field(name    =&gt; 'same_as_billing',
                         type    =&gt; 'checkbox',
                         options =&gt; 'Yes',
                         jsclick =&gt; 'this.form.submit()');
        }
    }
    # Fall through and print next page's form
    print $form-&gt;render;</code></pre><h2>DESCRIPTION</h2>
<p>This module works with &quot;CGI::FormBuilder&quot; to create multi-page forms. Each form is specified using the same options you would pass directly into <b>FormBuilder</b>. See CGI::FormBuilder for a list of these options.</p>
<p>The multi-page &quot;meta-form&quot; is a composite of the individual forms you specify, tied together via the special &quot;_page&quot; CGI param. The current form is available via the form() method, and the current page is available via page(). It's up to you to navigate appropriately:</p>

<pre>    my $multi = CGI::FormBuilder::Multi-&gt;new(...);
    # current form
    my $form  = $multi-&gt;form;
    $multi-&gt;page++;         # page forward
    $multi-&gt;page--;         # and back
    $multi-&gt;page = $multi-&gt;pages;   # goto last page
    # current form
    $form = $multi-&gt;form;
</pre>
<p>To make things are fluid as possible, you should title each of your forms, even if you're using a template. This will allow &quot;::Multi&quot; to create cross-links by-name instead of just &quot;Page 2&quot;.</p> <h2>METHODS</h2>
<p>The following methods are provided:</p> <h3>new(\%form1, \%form2, opt =&gt; val)</h3>
<p>This creates a new &quot;CGI::FormBuilder::Multi&quot; object. Forms are specified as hashrefs of options, in sequential order, similar to how fields are specified. The order the forms are in is the order that the pages will cycle through.</p>
<p>In addition to a hashref, forms can be directly specified as a $form object that has already been created. For existing objects, the below does not apply.</p>
<p>When the first non-ref argument is seen, then all remaining args are taken as common options that apply to all forms. In this way, you can specify global settings for things like &quot;method&quot; or &quot;header&quot; (which will likely be the same), and then override individual settings like &quot;fields&quot; and &quot;validate&quot; on a per-form basis.</p>
<p>If you do not wish to specify any options for your forms, you can instead just specify the &quot;pages&quot; option, for example:</p>

<pre>    my $multi = CGI::FormBuilder::Multi-&gt;new(pages =&gt; 3);
</pre>
<p>With this approach, you will have to dynamically assemble each page as you come to them. The mailing list can help.</p>
<p>The &quot;SYNOPSIS&quot; above is very representative of typical usage.</p> <h3><b>form()</b></h3>
<p>This returns the current page's form, as an object created directly by &quot;CGI::FormBuilder-&gt;new&quot;. All valid <b>FormBuilder</b> methods and options work on the form. To change which form is returned, us page().</p> <h3>page($num)</h3>
<p>This sets and returns the current page. It can accept a page number either as an argument, or directly as an assignment:</p>

<pre>    $multi-&gt;page(1);    # page 1
    $multi-&gt;page = 1;   # same thing
    $multi-&gt;page++;     # next page
    $multi-&gt;page--;     # back one
    if ($multi-&gt;page == $multi-&gt;pages) {
        # last page
    }
</pre>
<p>Hint: Usually, you should only change pages once you have validated the current page's form appropriately.</p> <h3><b>pages()</b></h3>
<p>This returns the total number of pages. Actually, what it returns is an array of all forms (and hence it has the alias forms()), which just so happens to become the length in a scalar context, just like anywhere else in Perl.</p> <h3>navbar($onoff)</h3>
<p>This returns a navigation bar that allows the user to jump between pages of the form. This is useful if you want to let a person fill out different pages out of order. In most cases, you do <i>not</i> want this, so it's off by default.</p>
<p>To use it, the best way is setting &quot;navbar =&gt; 1&quot; in new(). However, you can also get it yourself to render your own HTML:</p>

<pre>    my $html = $multi-&gt;navbar;      # scalar HTML
    my @link = $multi-&gt;navbar;      # array of links
</pre>
<p>This is useful in something like this:</p>

<pre>    my $nav = $multi-&gt;navbar;
    $form = $multi-&gt;form;
    $form-&gt;tmpl_param(navbar =&gt; $navbar);
</pre>
<p>The navbar will have two style classes: &quot;fb_multi_page&quot; for the current page's link, and &quot;fb_multi_link&quot; for the others.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder</p> <h2>REVISION</h2>
<p>$Id: Multi.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>

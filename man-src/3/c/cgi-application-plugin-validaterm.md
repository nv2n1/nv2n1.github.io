---
title: "CGI::Application::Plugin::ValidateRM(3)"
name: "cgi-application-plugin-validaterm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-validaterm/"
description: "CGI::Application::Plugin::ValidateRM – Help validate CGI::Application run modes using Data::FormValidator"
---

<p>CGI::Application::Plugin::ValidateRM – Help validate CGI::Application run modes using Data::FormValidator</p> <h2>SYNOPSIS</h2>
<pre><code> use CGI::Application::Plugin::ValidateRM;
 my  $results = $self-&gt;check_rm('form_display','_form_profile') || return $self-&gt;check_rm_error_page;
 # Optionally, you can pass additional options to HTML::FillInForm-&gt;fill()
 my $results = $self-&gt;check_rm('form_display','_form_profile', { fill_password =&gt; 0 })
        || return $self-&gt;check_rm_error_page;</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::ValidateRM helps to validate web forms when using the CGI::Application framework and the Data::FormValidator module.</p> <h3><b>check_rm()</b></h3>
<p>Validates a form displayed in a run mode with a &quot;Data::FormValidator&quot; profile, returning the results and possibly an a version of the form page with errors marked on the page.</p>
<p>In scalar context, it returns simply the Data::FormValidator::Results object which conveniently evaluates to false in a boolean context if there were any missing or invalid fields. This is the recommended calling convention.</p>
<p>In list context, it returns the results object followed by the error page, if any. This was the previous recommended syntax, and was used like this:</p>

<pre> my ($results,$err_page) = $self-&gt;check_rm('form_display','_form_profile');
 return $err_page if $err_page;
</pre>
<p>The inputs are as follows:</p>
<dl> 
<dt>Return run mode</dt> 
<dd>This run mode will be used to generate an error page, with the form re-filled (using HTML::FillInForm) and error messages in the form. This page will be returned as a second output parameter. <p>The errors will be passed in as a hash reference, which can then be handed to a templating system for display. Following the above example, the <b>form_display()</b> routine might look like:</p>  <pre> sub form_display {
    my $self = shift;
    my $errs = shift;                             # &lt;-- prepared for form reloading
    my $t = $self-&gt;load_tmpl('form_display.html');
    $t-&gt;param($errs) if $errs;                    # &lt;-- Also necessary.
    # ...
 }
    </pre> <p>The fields should be prepared using Data::FormValidator's built-in support for returning error messages as a hash reference. See the documentation for &quot;msgs&quot; in the Data::FormValidator::Results documentation.</p> <p>Returning the errors with a prefix, such as &quot;err_&quot; is recommended. Using &quot;any_errors&quot; is also recommended to make it easy to display a general &quot;we have some errors&quot; message.</p> <p>HTML::Template users may want to pass &quot;die_on_bad_params=&gt;0&quot; to the HTML::Template constructor to prevent the presence of the &quot;err_&quot; tokens from triggering an error when the errors are <i>not</i> being displayed.</p> </dd> 
<dt>Data::FormValidator profile</dt> 
<dd>This can either be provided as a hash reference, or as the name of a CGI::Application method that will return such a hash reference.</dd> 
<dt>HTML::FillInForm options (optional)</dt> 
<dd>If desired, you can pass additional options to the HTML::FillInForm <b>fill()</b> method through a hash reference. See an example above.</dd>
</dl>
<p><i>Additional Options</i></p>
<p>To control things even more, you can set parameters in your CGI::Application object itself.</p>
<dl> 
<dt>dfv_defaults</dt> 
<dd>The value of the 'dfv_defaults' param is optionally used to pass defaults to the Data::FormValidator <b>new()</b> constructor.  <pre>  $self-&gt;param(dfv_defaults =&gt; { filters =&gt; ['trim'] })
    </pre> <p>By setting this to a hash reference of defaults in your &quot;cgiapp_init&quot; routine in your own super-class, you could make it easy to share some default settings for Data::FormValidator across several forms. Of course, you could also set parameter through an instance script via the PARAMS key.</p> <p>Here's an example that I've used:</p>  <pre> sub cgiapp_init {
     my $self = shift;
     # Set some defaults for DFV unless they already exist.
     $self-&gt;param('dfv_defaults') ||
         $self-&gt;param('dfv_defaults', {
                 missing_optional_valid =&gt; 1,
                 filters =&gt; 'trim',
                 msgs =&gt; {
                     any_errors =&gt; 'err__',
                     prefix     =&gt; 'err_',
                     invalid    =&gt; 'Invalid',
                     missing    =&gt; 'Missing',
                     format =&gt; '&lt;span class=&quot;dfv-errors&quot;&gt;%s&lt;/span&gt;',
                 },
             });
 }
    </pre> <p>Now all my applications that inherit from a super class with this &quot;cgiapp_init()&quot; routine and have these defaults, so I don't have to add them to every profile.</p> </dd> 
<dt>dfv_fif_class</dt> 
<dd>By default this plugin uses HTML::FillInForm to fill in the forms on the error pages with the given values. This option let's you change that so it uses an HTML::FillInForm compatible class (like a subclass) to do the same work.  <pre>    $self-&gt;param(dfv_fif_class =&gt; 'HTML::FillInForm::SuperDuper');
    </pre> </dd> 
<dt>dfv_fif_defaults</dt> 
<dd>The value of the 'dfv_fif_defaults' param is optionally used to pass defaults to the HTML::FillInForm &quot;fill()&quot; method.  <pre>    $self-&gt;param(dfv_fif_defaults =&gt; {ignore_fields =&gt; ['rm']})
    </pre> <p>By setting this to a hash reference of defaults in your &quot;cgiapp_init&quot; routine in your own super-class, you could make it easy to share some default settings for HTML::FillInForm across several forms. Of course, you could also set parameter through an instance script via the PARAMS key.</p> </dd>
</dl> <h3>CGI::Application::Plugin::Forward support</h3>
<p>Experimental support has been added for CGI::Application::Plugin::Forward, which keeps the current run mode up to date. This would be useful if you were automatically generating a template name based on the run mode name, and you wanted this to work with the form run mode used with ::ValidateRM.</p>
<p>If we detect that ::Forward is loaded, we will set the current run mode name to be accurate while the error page is being generated, and then set it back to the previous value afterwards. There is a caveat: This currently only works when the run mode name is the same as the subroutine name for the form page. If they differ, the current run mode name inside of the form page will be inaccurate. If this is a problem for you, get in touch to discuss a solution.</p> <h3><b>check_rm_error_page()</b></h3>
<p>After <b>check_rm()</b> is called this accessor method can be used to retrieve the error page described in the <b>check_rm()</b> docs above. The method has an alias named &quot;dfv_error_page()&quot; if you find that more intuitive.</p> <h3><b>dfv_results()</b></h3>
<pre> $self-&gt;dfv_results;
</pre>
<p>After &quot;check_rm()&quot; or &quot;validate_rm()&quot; has been called, the DFV results object can also be accessed through this method. I expect this to be most useful to other plugin authors.</p> <h3><b>validate_rm()</b></h3>
<p>Works like &quot;check_rm&quot; above, but returns the old style $valid hash reference instead of the results object. It's no longer recommended, but still supported.</p> <h2>EXAMPLE</h2>
<p>In a CGI::Application module:</p>

<pre> # This is the run mode that will be validated. Notice that it accepts
 # some errors to be passed in, and on to the template system.
 sub form_display {
        my $self = shift;
        my $errs = shift;
        my $t = $self-&gt;load_tmpl('page.html');
        $t-&gt;param($errs) if $errs;
        return $t-&gt;output;
 }
 sub form_process {
        my $self = shift;
        use CGI::Application::Plugin::ValidateRM (qw/check_rm/);
        my ($results, $err_page) = $self-&gt;check_rm('form_display','_form_profile');
        return $err_page if $err_page;
        #..  do something with DFV $results object now
        my $t = $self-&gt;load_tmpl('success.html');
        return $t-&gt;output;
 }
 sub _form_profile {
        return {
                required =&gt; 'email',
                msgs =&gt; {
                        any_errors =&gt; 'some_errors',
                        prefix =&gt; 'err_',
                },
        };
 }
</pre>
<p>In page.html:</p>

<pre> &lt;!-- tmpl_if some_errors --&gt;
        &lt;h3&gt;Some fields below are missing or invalid&lt;/h3&gt;
 &lt;!-- /tmpl_if --&gt;
 &lt;form&gt;
        &lt;input type=&quot;text&quot; name=&quot;email&quot;&gt; &lt;!-- tmpl_var err_email --&gt;
 &lt;/form&gt;
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application, Data::FormValidator, HTML::FillInForm, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Mark Stosberg &lt;mark@summersault.com&gt;</p> <h2>MAILING LIST</h2>
<p>If you have any questions, comments, bug reports or feature suggestions, post them to the support mailing list! This the Data::FormValidator list. To join the mailing list, visit &lt;http://lists.sourceforge.net/lists/listinfo/cascade-dataform&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2003-2005 Mark Stosberg &lt;mark@summersault.com&gt;</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of either:</p>
<p>a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version,</p>
<p>or</p>
<p>b) the &quot;Artistic License&quot;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See either the GNU General Public License or the Artistic License for more details.</p>
<p>For a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>

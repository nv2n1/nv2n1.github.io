---
title: "CGI::Application::Plugin::Authentication::Store(3)"
name: "cgi-application-plugin-authentication-store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-store/"
description: "CGI::Application::Plugin::Authentication::Store – Base module for building storage classes for the CGI::Application::Plugin::Authentication plugin"
---

<p>CGI::Application::Plugin::Authentication::Store – Base module for building storage classes for the CGI::Application::Plugin::Authentication plugin</p> <h2>SYNOPSIS</h2>
<pre><code> package CGI::Application::Plugin::Authentication::Store::MyStore;
 use base qw(CGI::Application::Plugin::Authentication::Store);
  sub fetch {
      my $self   = shift;
      my @params = @_;
      ...
  }
  sub save {
      my $self   = shift;
      my %params = @_;
      ...
  }
  sub delete {
      my $self   = shift;
      my @params = @_;
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a base class for all storage classes for the CGI::Application::Plugin::Authentication plugin. Each storage class is required to provide three methods that fetch, save and delete data from the store. The information that is saved will be text based, so there is no need to flatten any of the data that is to be stored.</p> <h2>METHODS TO OVERRIDE</h2>
<p>The following three (and one optional) methods should be provided by the subclass.</p> <h3>fetch</h3>
<p>This method accepts a list of parameters and will return a list of values from the store matching those parameters.</p> <h3>save</h3>
<p>This method accepts a hash of parameters and values and will save those parameters in the store.</p> <h3>delete</h3>
<p>This method accepts a list of parameters and will delete those parameters from the store.</p> <h3>clear</h3>
<p>A call to this method will remove all information about the current user out of the store (should be provided by the subclass, but is not required to be).</p> <h2>OTHER METHODS</h2>
<p>The following methods are also provided by the CGI::Application::Plugin::Authentication::Store base class.</p> <h3>new</h3>
<p>This is a constructor that can create a new Store object. It requires an Authentication object as its first parameter, and any number of other parameters that will be used as options depending on which Store object is being created. You shouldn't need to call this as the Authentication plugin takes care of creating Store objects.</p> <h3>initialize</h3>
<p>This method will be called right after a new Store object is created. So any startup customizations can be dealt with here.</p> <h3>options</h3>
<p>This will return a list of options that were provided when this store was configured by the user.</p> <h3>authen</h3>
<p>This will return the underlying CGI::Application::Plugin::Authentication object. In most cases it will not be necessary to access this.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Store, CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

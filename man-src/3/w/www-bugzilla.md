---
title: "WWW::Bugzilla(3)"
name: "www-bugzilla"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-bugzilla/"
description: "WWW::Bugzilla – Handles submission/update of bugzilla bugs via WWW::Mechanize."
---

<p>WWW::Bugzilla – Handles submission/update of bugzilla bugs via WWW::Mechanize.</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Bugzilla;
    # create new bug
    my $bz = WWW::Bugzilla-&gt;new(    server =&gt; 'www.mybugzilla.com', 
                                    email =&gt; 'buguser@bug.com',
                                    password =&gt; 'mypassword' );
    # enter info into some fields and save new bug
    # get list of available version choices
    my @versions = $bz-&gt;available('version');
    # set version
    $bz-&gt;version( $versions[0] );
    # get list of available products
    my @products = $bz-&gt;available('product');
    # set product
    $bz-&gt;product( $products[0] );
    # get list of components available
    my @components = $bz-&gt;available('component');
    # set component
    $bz-&gt;component( $components[0] );
    # optionally do the same for platform, os, priority, severity.
    $bz-&gt;assigned_to( 'joeschmoe@whatever.com' );
    $bz-&gt;summary( $some_text );
    $bz-&gt;description( $some_more_text );
    # submit bug, returning new bug number
    my $bug_number = $bz-&gt;commit;
    # all of the above could have been done in a much easier
    # way, had we known what values to use. See below:
    my $bz = WWW::Bugzilla-&gt;new(    server =&gt; 'www.mybugzilla.com',
                                    email =&gt; 'buguser@bug.com',
                                    password =&gt; 'mypassword' 
                                    version =&gt; 'Alpha',
                                    product =&gt; 'MyProduct',
                                    component =&gt; 'API',
                                    assigned_to =&gt; 'joeschmoe@whatever.com',
                                    summary =&gt; $some_text,
                                    description =&gt; $some_more_text);
    my $bug_number = $bz-&gt;commit;
    # Below is an example of how one would update a bug.
    my $bz = WWW::Bugzilla-&gt;new(    server =&gt; 'www.mybugzilla.com',
                                    email =&gt; 'buguser@bug.com',
                                    password =&gt; 'mypassword' 
                                    bug_number =&gt; 46 );
    # show me the chosen component
    my $component = $bz-&gt;component;
    # change component
    $bz-&gt;component( 'Test Failures' );
    $bz-&gt;add_cc( 'me@me.org' );
    $bz-&gt;add_attachment(    filepath =&gt; '/home/me/file.txt',
                            description =&gt; 'description text',
                            is_patch =&gt; 0,
                            comment =&gt; 'comment text here' );
    $bz-&gt;additional_comments( "comments here");
    # below are examples of changing bug status
    $bz-&gt;change_status("assigned");
    $bz-&gt;change_status("fixed");
    $bz-&gt;change_status("later");
    $bz-&gt;mark_as_duplicate("12");
    $bz-&gt;reassign("someone@else.com");
    $bz-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Bugzilla currently provides an API to posting new Bugzilla bugs, as well as updating existing Bugzilla bugs.</p> <h2>INTERFACE</h2> <h3>METHODS</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Initialize WWW::Bugzilla object. If bug_number is passed in, will initialize as existing bug. Will <b>croak()</b> unless the Bugzilla login page on server specified returns a 200 or 404. <b>new()</b> supports the following name-value parameters.</dd>
</dl> <dl> 
<dt>server (required)</dt> 
<dd>URL of the bugzilla server you wish to interface with. Do not place http:// or https:// in front of the url (see 'use_ssl' option below)</dd> 
<dt>email (required)</dt> 
<dd>Your email address used by bugzilla, in other words your bugzilla login.</dd> 
<dt>password (required)</dt> 
<dd>Bugzilla password.</dd> 
<dt>use_ssl (optional)</dt> 
<dd>If set, will use https:// protocol, defaults to http://. <p>NOTE: This option requires Crypt::SSLeay.</p> </dd> 
<dt>product</dt> 
<dd>Bugzilla product name, required if entering new bug (not updating).</dd> 
<dt>bug_number (optional)</dt> 
<dd>If you mean to update an existing bug (not create a new one) include a valid bug number here.</dd> 
<dt>version component status assigned_to resolution dup_id assigned_to summary bug_number description os platform severity priority cc url add_cc target_milestone status_whiteboard keywords depends_on blocks additional_comments</dt> 
<dd>These are fields that can be initialized on <b>new()</b>, useful for new bugs. Please note that some of these fields apply only to bugs being updated, and if you set them here, they will be overridden if the value is already set in the actual bug on the server. These fields also have their own get/set methods (see below).</dd>
</dl> 
<dl> 
<dt><b>product()</b> <b>version()</b> <b>component()</b> <b>status()</b> <b>assigned_to()</b> <b>resolution()</b> <b>dup_id()</b> <b>assigned_to()</b> <b>summary()</b> <b>bug_number()</b> <b>description()</b> <b>os()</b> <b>platform()</b> <b>severity()</b> <b>priority()</b> <b>cc()</b> <b>url()</b> <b>add_cc()</b> <b>target_milestone()</b> <b>status_whiteboard()</b> <b>keywords()</b> <b>depends_on()</b> <b>blocks()</b> <b>additional_comments()</b></dt> 
<dd>get/set the value of these bug fields. Some apply only to new bugs, some only to bugs being updated. <b>commit()</b> must be called to save these permanently.</dd> 
<dt><b>available()</b></dt> 
<dd>Returns list of available options for field requested. Below are known valid fields: <p>product platform os version priority severity component target_milestone</p> </dd> 
<dt><b>product()</b></dt> 
<dd>Set the Product for the bug</dd> 
<dt><b>reassign()</b></dt> 
<dd>Mark bug being updated as reassigned to another user. Takes email address as parameter. Status/resolution will not be updated until <b>commit()</b> is called.</dd> 
<dt><b>mark_as_duplicate()</b></dt> 
<dd>Mark bug being updated as duplicate of another bug number. Takes bug number as argument. Status/resolution will not be updated until <b>commit()</b> is called.</dd> 
<dt><b>change_status()</b></dt> 
<dd>Change status of bug being updated. Status/resolution will not be updated until <b>commit()</b> is called. The following are valid options (case-insensitive): <p>assigned fixed invalid wontfix later remind worksforme reopen verified closed</p> </dd> 
<dt><b>add_attachment()</b></dt> 
<dd>Adds attachment to existing bug - will not work for new bugs. Below are available params:</dd>
</dl> <ul> <li>filepath (required)</li> <li>description (required)</li> <li>is_patch (optional boolean)</li> <li>content_type - Autodetected if not defined.</li> <li>comment (optional)</li> <li>finished - will not return object to update form if set (optional boolean)</li>
</ul> 
<dl> 
<dt><b>list_attachments()</b></dt> 
<dd>Lists attachments that are attached to an existing bug - will not work for new bugs.</dd> 
<dt><b>get_attachment()</b></dt> 
<dd>Get the specified attachment from an existing bug - will not work for new bugs.</dd> 
<dt><b>obsolete_attachment()</b></dt> 
<dd>Mark the specified attachment obsolete. - will not work for new bugs.</dd> 
<dt><b>commit()</b></dt> 
<dd>Submits bugzilla new or update form. Returns bug_number. Optionally takes parameter finished- if set will you are done updating the bug, and wil not return you to the update page.</dd> 
<dt>check_error ()</dt> 
<dd>Checks if an error was given, croaking if it did.</dd> 
<dt>get_products ()</dt> 
<dd>Gets a list of products</dd> 
<dt><b>get_comments()</b></dt> 
<dd>Lists comments made on an existing bug - will not work for new bugs.</dd>
</dl> <h2>BUGS, IMPROVEMENTS</h2>
<p>There may well be bugs in this module. Using it as I have, I just have not run into any. In addition, this module does not support ALL of Bugzilla's features. I will consider any patches or improvements, just send me an email at the address listed below.</p> <h2>AUTHOR</h2>
<p>Maintained by: <br/> Brian Caswell, bmc@shmoo.com</p>
<p>Originally written by: <br/> Matthew C. Vella, the_mcv@yahoo.com</p> <h2>LICENSE</h2>
<pre>  WWW::Bugzilla - Module providing API to create or update Bugzilla bugs.
  Copyright (C) 2003 Matthew C. Vella (the_mcv@yahoo.com)
  Portions Copyright (C) 2006 Brian Caswell (bmc@shmoo.com)
                                                                      
  This module is free software; you can redistribute it and/or modify it
  under the terms of either:
                                                                      
  a) the GNU General Public License as published by the Free Software
  Foundation; either version 1, or (at your option) any later version,                                                                      
  or
                                                                      
  b) the &quot;Artistic License&quot; which comes with this module.
                                                                      
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See either
  the GNU General Public License or the Artistic License for more details.
                                                                      
  You should have received a copy of the Artistic License with this
  module, in the file ARTISTIC.  If not, I'll be glad to provide one.
                                                                      
  You should have received a copy of the GNU General Public License
  along with this program; if not, write to the Free Software
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307
  USA
</pre>

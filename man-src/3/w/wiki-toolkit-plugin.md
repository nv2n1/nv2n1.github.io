---
title: "Wiki::Toolkit::Plugin(3)"
name: "wiki-toolkit-plugin"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-plugin/"
description: "Wiki::Toolkit::Plugin – A base class for Wiki::Toolkit plugins."
---

<p>Wiki::Toolkit::Plugin – A base class for Wiki::Toolkit plugins.</p> <h2>DESCRIPTION</h2>
<p>Provides methods for accessing the backend store, search and formatter objects of the Wiki::Toolkit object that a plugin instance is registered with.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Wiki::Toolkit::Plugin::Foo;
  use base qw( Wiki::Toolkit::Plugin);
  # And then in your script:
  my $wiki = Wiki::Toolkit-&gt;new( ... );
  my $plugin = Wiki::Toolkit::Plugin::Foo-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $plugin );
  my $node = $plugin-&gt;datastore-&gt;retrieve_node( "Home" );</code></pre><h2>POSSIBLE METHODS</h2>
<dl> 
<dt><b>pre_moderate</b></dt> 
<dd> <pre>  Called before moderation is performed.
  Allows changes to the parameters used in moderation.
  my %args = @_;
  my ($name_ref,$version_ref) = @args{ qw( node version ) };
  $$name_ref =~ s/\s/_/g;
  return 0;
    </pre> </dd> 
<dt><b>post_moderate</b></dt> 
<dd> <pre>  Called after moderation has been performed.
  Allows additional actions to occur after node moderation.
  my %args = @_;
  my ($node,$node_id,$version) = 
     @args{ qw( node node_id version ) };
  &amp;update_pending_list($node,$version);
    </pre> </dd> 
<dt><b>pre_rename</b></dt> 
<dd> <pre>  Called before a rename is performed.
  Allows changes to the parameters used by rename.
  my %args = @_;
  my ($old_name_ref,$new_name_ref,$create_new_versions_ref) = 
     @args{ qw( old_name new_name create_new_versions ) };
  $$old_name_ref =~ s/\s/_/g;
  $$new_name_ref =~ s/\s/_/g;
  return 0;
    </pre> </dd> 
<dt><b>post_rename</b></dt> 
<dd> <pre>  Called after a rename has been performed.
  Allows additional actions to occur after node renames.
  my %args = @_;
  my ($old_name,$new_name,$node_id) =
     @args{ qw( old_name new_name node_id ) };
  &amp;recalculate_category_listings();
    </pre> </dd> 
<dt><b>pre_retrieve</b></dt> 
<dd> <pre>  Called before a retrieve is performed.
  Allows changes to the parameters used by retrieve.
  my %args = @_;
  my ($name_ref,$version_ref) = @args{ qw( node version ) };
  return &amp;check_retrive_allowed($$name_ref);
  TODO: Allow declining of the read.
    </pre> </dd> 
<dt><b>pre_write</b></dt> 
<dd> <pre>  Called before a write is performed.
  Allows changes to the parameters used by the write;
  my %args = @_;
  my ($node_ref,$content_ref,$metadata_ref) = 
      @args{ qw( node content metadata ) };
  $$content_ref =~ s/\bpub\b/Pub/g;
  return 1;
    </pre> </dd> 
<dt><b>post_write</b></dt> 
<dd> <pre>  Called after a write has been performed.
  Allows additional actions to occur after node writes.
  my %args = @_;
  my ($node,$node_id,$version,$content,$metadata) =
     @args{ qw( node node_id version content metadata ) };
  &amp;log_node_write($node,gmtime);
    </pre> </dd> 
<dt><b>post_delete</b></dt> 
<dd> <pre>  Called after a delete has been performed.
  Allows additional actions to occur after node deletions.
  my %args = @_;
  my ($node,$node_id,$version) = 
     @args{ qw( node node_id version ) };
  &amp;log_node_delete($node,gmtime);
    </pre> </dd>
</dl> <h2>DECLINING ACTIONS FROM PRE_ METHODS</h2>
<pre>  Note: This functionality is missing for pre_retrieve
  It is possible for the pre_ methods (eg C&lt;pre_write&gt;) to
  decline the action. This could be due to an authentication
  check done by the plugin, due to the content, or whatever else
  the plugin fancies. There are three possible return values from
  a pre_ plugin:
  C&lt;-1&gt; - Deny this action
  C&lt;0&gt; or C&lt;undef&gt; - I have no opinion
  C&lt;1&gt; - Allow this action
  If you have only zeros, the action will be allowed. If you have ones
  and zeros, it will also be allowed.
  If you have minus ones and zeros, it will be denied. If you have minus
  ones, ones and zeros, the sum will be used to decide. 
  For default deny, have one plugin return -1, and another only return 1 
  if the action is explicity allowed)
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  sub new {
      my $class = shift;
      my $self = bless {}, $class;
      $self-&gt;_init if $self-&gt;can(&quot;_init&quot;);
      return $self;
  }
    </pre> <p>Generic contructor, just returns a blessed object.</p> </dd> 
<dt><b>wiki</b></dt> 
<dd>Returns the Wiki::Toolkit object, or &quot;undef&quot; if the &quot;register_plugin&quot; method hasn't been called on a Wiki::Toolkit object yet.</dd> 
<dt><b>datastore</b></dt> 
<dd>Returns the backend store object, or &quot;undef&quot; if the &quot;register_plugin&quot; method hasn't been called on a Wiki::Toolkit object yet.</dd> 
<dt><b>indexer</b></dt> 
<dd>Returns the backend search object, or &quot;undef&quot; if the &quot;register_plugin&quot; method hasn't been called on a Wiki::Toolkit object yet, or if the wiki object had no search object defined.</dd> 
<dt><b>formatter</b></dt> 
<dd>Returns the backend formatter object, or &quot;undef&quot; if the &quot;register_plugin&quot; method hasn't been called on a Wiki::Toolkit object yet.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-4 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

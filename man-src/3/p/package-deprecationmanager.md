---
title: "Package::DeprecationManager(3)"
name: "package-deprecationmanager"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-deprecationmanager/"
description: "Package::DeprecationManager – Manage deprecation warnings for your distribution"
---

<p>Package::DeprecationManager – Manage deprecation warnings for your distribution</p> <h2>VERSION</h2>
<p>version 0.18</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class;
  use Package::DeprecationManager -deprecations =&gt; {
      'My::Class::foo' =&gt; '0.02',
      'My::Class::bar' =&gt; '0.05',
      'feature-X'      =&gt; '0.07',
  };
  sub foo {
      deprecated( 'Do not call foo!' );
      ...
  }
  sub bar {
      deprecated();
      ...
  }
  sub baz {
      my %args = @_;
      if ( $args{foo} ) {
          deprecated(
              message =&gt; ...,
              feature =&gt; 'feature-X',
          );
      }
  }
  package Other::Class;
  use My::Class -api_version =&gt; '0.04';
  My::Class-&gt;new()-&gt;foo(); # warns
  My::Class-&gt;new()-&gt;bar(); # does not warn
  My::Class-&gt;new()-&gt;bar(); # does not warn again</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to manage a set of deprecations for one or more modules.</p>
<p>When you import &quot;Package::DeprecationManager&quot;, you must provide a set of &quot;-deprecations&quot; as a hash ref. The keys are &quot;feature&quot; names, and the values are the version when that feature was deprecated.</p>
<p>In many cases, you can simply use the fully qualified name of a subroutine or method as the feature name. This works for cases where the whole subroutine is deprecated. However, the feature names can be any string. This is useful if you don't want to deprecate an entire subroutine, just a certain usage.</p>
<p>You can also provide an optional array reference in the &quot;-ignore&quot; parameter.</p>
<p>The values to be ignored can be package names or regular expressions (made with &quot;qr//&quot;). Use this to ignore packages in your distribution that can appear on the call stack when a deprecated feature is used.</p>
<p>As part of the import process, &quot;Package::DeprecationManager&quot; will export two subroutines into its caller. It provides an &quot;import()&quot; sub for the caller and a &quot;deprecated()&quot; sub.</p>
<p>The &quot;import()&quot; sub allows callers of <i>your</i> class to specify an &quot;-api_version&quot; parameter. If this is supplied, then deprecation warnings are only issued for deprecations with API versions earlier than the one specified.</p>
<p>You must call the &quot;deprecated()&quot; sub in each deprecated subroutine. When called, it will issue a warning using &quot;Carp::cluck()&quot;.</p>
<p>The &quot;deprecated()&quot; sub can be called in several ways. If you do not pass any arguments, it will generate an appropriate warning message. If you pass a single argument, this is used as the warning message.</p>
<p>Finally, you can call it with named arguments. Currently, the only allowed names are &quot;message&quot; and &quot;feature&quot;. The &quot;feature&quot; argument should correspond to the feature name passed in the &quot;-deprecations&quot; hash.</p>
<p>If you don't explicitly specify a feature, the &quot;deprecated()&quot; sub uses &quot;caller()&quot; to identify its caller, using its fully qualified subroutine name.</p>
<p>A given deprecation warning is only issued once for a given package. This module tracks this based on both the feature name <i>and</i> the error message itself. This means that if you provide several different error messages for the same feature, all of those errors will appear.</p> <h3>Other <b>import()</b> subs</h3>
<p>This module works by installing an &quot;import&quot; sub in any package that uses it. If that package <i>already</i> has an &quot;import&quot; sub, then that &quot;import&quot; will be called after any arguments passed for &quot;Package::DeprecationManager&quot; are stripped out. You need to define your &quot;import&quot; sub before you &quot;use Package::DeprecationManager&quot; to make this work:</p>

<pre>  package HasExporter;
  use Exporter qw( import );
  use Package::DeprecationManager -deprecations =&gt; {
      'HasExporter::foo' =&gt; '0.02',
  };
  our @EXPORT_OK = qw( some_sub another_sub );
</pre> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time, which seems unlikely at best.</p>
<p>To donate, log into PayPal and send money to autarch@urth.org or use the button on this page: &lt;http://www.urth.org/~autarch/fs-donation.html&gt;</p> <h2>CREDITS</h2>
<p>The idea for this functionality and some of its implementation was originally created as Class::MOP::Deprecated by Goro Fuji.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-package-deprecationmanager@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/moose/Package-DeprecationManager/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Package-DeprecationManager can be found at &lt;https://github.com/moose/Package-DeprecationManager&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

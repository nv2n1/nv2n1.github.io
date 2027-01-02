---
title: "Mojolicious::Plugin::AssetPack::Pipe(3)"
name: "mojolicious-plugin-assetpack-pipe"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe/"
description: "Mojolicious::Plugin::AssetPack::Pipe – Base class for a pipe"
---

<p>Mojolicious::Plugin::AssetPack::Pipe – Base class for a pipe</p> <h2>SYNOPSIS</h2>
<h3>Write a custom pipe</h3><pre><code>  package MyApp::MyCoolPipe;
  use Mojo::Base "Mojolicious::Plugin::AssetPack::Pipe";
  use Mojolicious::Plugin::AssetPack::Util qw(diag DEBUG);
  sub process {
    my ($self, $assets) = @_;
    # Normally a Mojolicious::Plugin::AssetPack::Store object
    my $store = $self-&gt;assetpack-&gt;store;
    # Loop over Mojolicious::Plugin::AssetPack::Asset objects
    $assets-&gt;each(
      sub {
        my ($asset, $index) = @_;
        # Skip every file that is not css
        return if $asset-&gt;format ne "css";
        # Change $attr if this pipe will modify $asset attributes
        my $attr    = $asset-&gt;TO_JSON;
        my $content = $asset-&gt;content;
        # Private name to load/save meta data under
        $attr-&gt;{key} = "coolpipe";
        # Return asset if already processed
        if ($content !~ /white/ and $file = $store-&gt;load($attr)) {
          return $asset-&gt;content($file);
        }
        # Process asset content
        diag q(Replace white with red in "%s".), $asset-&gt;url if DEBUG;
        $content =~ s!white!red!g;
        $asset-&gt;content($store-&gt;save(\$content, $attr))-&gt;minified(1);
      }
    );
  }</code></pre><h3>Use the custom pipe</h3><pre><code>  use Mojolicious::Lite;
  plugin AssetPack =&gt; {pipes =&gt; [qw(MyApp::MyCoolPipe Css)]};</code></pre><p>Note that the above will not load the other default pipes, such as Mojolicious::Plugin::AssetPack::Pipe::JavaScript.</p><h2>DESCRIPTION</h2>
<p>This is the base class for all pipe classes.</p> <h2>ATTRIBUTES</h2> <h3>assetpack</h3>
<pre>  $obj = $self-&gt;assetpack;
</pre>
<p>Holds a Mojolicious::Plugin::AssetPack object.</p> <h3>topic</h3>
<pre>  $str = $self-&gt;topic;
  $self = $self-&gt;topic(&quot;app.css&quot;);
</pre>
<p>Returns the name of the current asset topic.</p> <h2>METHODS</h2> <h3>after_process</h3>
<pre>  $self-&gt;after_process(Mojo::Collection-&gt;new);
</pre>
<p>&quot;process&quot; in Mojolicious::Plugin::AssetPack will call this method before any of the pipe &quot;process&quot; method is called.</p>
<p>Note that this method is not defined in Mojolicious::Plugin::AssetPack::Pipe!</p> <h3>app</h3>
<pre>  $obh = $self-&gt;app;
</pre>
<p>Returns the Mojolicious application object.</p> <h3>before_process</h3>
<pre>  $self-&gt;before_process(Mojo::Collection-&gt;new);
</pre>
<p>&quot;process&quot; in Mojolicious::Plugin::AssetPack will call this method after all of the pipes &quot;process&quot; method is called.</p>
<p>Note that this method is not defined in Mojolicious::Plugin::AssetPack::Pipe!</p> <h3>process</h3>
<pre>  $self-&gt;process(Mojo::Collection-&gt;new);
</pre>
<p>A method used to process the assets. Each of the element in the collection will be a Mojolicious::Plugin::AssetPack::Asset object or an object with the same API.</p>
<p>This method need to be defined in the subclass.</p> <h3>run</h3>
<pre>  $self-&gt;run([som_app =&gt; @args], \$stdin, \$stdout, ...);
</pre>
<p>See &quot;run3&quot; in IPC::Run3 for details about the arguments. This method will try to call _install_some_app() unless &quot;som_app&quot; was found in PATH. This method could then try to install the application and must return the path to the installed application.</p> <h2>SEE ALSO</h2>
<ul> <li>Mojolicious::Plugin::AssetPack</li> <li>Mojolicious::Plugin::AssetPack::Asset</li> <li>Mojolicious::Plugin::AssetPack::Store</li> <li>Mojolicious::Plugin::AssetPack::Util</li>
</ul>

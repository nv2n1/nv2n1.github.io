---
title: "Pod::Readme::Plugin(3)"
name: "pod-readme-plugin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme-plugin/"
description: "Pod::Readme::Plugin – Plugin role for Pod::Readme"
---

<p>Pod::Readme::Plugin – Plugin role for Pod::Readme</p> <h2>DESCRIPTION</h2>
<p>Pod::Readme v1.0 and later supports plugins that extend the capabilities of the module.</p> <h2>WRITING PLUGINS</h2>
<p>Writing plugins is straightforward. Plugins are Moo::Role modules in the &quot;Pod::Readme::Plugin&quot; namespace. For example,</p>

<pre>  package Pod::Readme::Plugin::myplugin;
  use Moo::Role;
  sub cmd_myplugin {
      my ($self, @args) = @_;
      my $res = $self-&gt;parse_cmd_args( [qw/ arg1 arg2 /], @args );
      ...
  }
</pre>
<p>When Pod::Readme encounters POD with</p>

<pre>  =for readme plugin myplugin arg1 arg2
</pre>
<p>the plugin role will be loaded, and the &quot;cmd_myplugin&quot; method will be run.</p>
<p>Note that you do not need to specify a &quot;cmd_myplugin&quot; method.</p>
<p>Any method prefixed with &quot;cmd_&quot; will be a command that can be called using the &quot;=for readme command&quot; syntax.</p>
<p>A plugin parses arguments using the &quot;parse_cmd_arguments&quot; method and writes output using the write methods noted above.</p>
<p>See some of the included plugins, such as Pod::Readme::Plugin::version for examples.</p>
<p>Any attributes in the plugin should be prefixed with the name of the plugin, to avoid any conflicts with attribute and method names from other plugins, e.g.</p>

<pre>  use Types::Standard qw/ Int /;
  has 'myplugin_heading_level' =&gt; (
    is      =&gt; 'rw',
    isa     =&gt; Int,
    default =&gt; 1,
    lazy    =&gt; 1,
  );
</pre>
<p>Attributes should be lazy to ensure that their defaults are properly set.</p>
<p>Be aware that changing default values of an attribute based on arguments means that the next time a plugin method is run, the defaults will be changed.</p>
<p>Custom types in Pod::Readme::Types may be useful for attributes when writing plugins, e.g.</p>

<pre>  use Pod::Readme::Types qw/ File HeadingLevel /;
  has 'myplugin_file' =&gt; (
    is      =&gt; 'rw',
    isa     =&gt; File,
    coerce  =&gt; sub { File-&gt;coerce(@_) },
    default =&gt; 'Changes',
    lazy =&gt; 1,
  );
  # We add this file to the list of dependencies
  around 'depends_on' =&gt; sub {
    my ($orig, $self) = @_;
    return ($self-&gt;myplugin_file, $self-&gt;$orig);
  };
</pre> <h2>ATTRIBUTES</h2> <h3>&quot;verbatim_indent&quot;</h3>
<p>The number of columns to indent a verbatim paragraph.</p> <h2>METHODS</h2> <h3>&quot;parse_cmd_args&quot;</h3>
<pre>  my $hash_ref = $self-&gt;parse_cmd_args( \@allowed_keys, @args);
</pre>
<p>This command parses arguments for a plugin and returns a hash reference containing the argument values.</p>
<p>The @args parameter is a list of arguments passed to the command method by Pod::Readme::Filter.</p>
<p>If an argument contains an equals sign, then it is assumed to take a string. (Strings containing whitespace should be surrounded by quotes.)</p>
<p>Otherwise, an argument is assumed to be boolean, which defaults to true. If the argument is prefixed by &quot;no-&quot; or &quot;no_&quot; then it is given a false value.</p>
<p>If the @allowed_keys parameter is given, then it will reject argument keys that are not in that list.</p>
<p>For example,</p>

<pre>  my $res = $self-&gt;parse_cmd_args(
              undef,
              'arg1',
              'no-arg2',
              'arg3=&quot;This is a string&quot;',
              'arg4=value',
  );
</pre>
<p>will return a hash reference containing</p>

<pre>  {
     arg1 =&gt; 1,
     arg2 =&gt; 0,
     arg3 =&gt; 'This is a string',
     arg4 =&gt; 'value',
  }
</pre> <h3>&quot;write_verbatim&quot;</h3>
<pre>  $self-&gt;write_verbatim($text);
</pre>
<p>A utility method to write verbatim text, indented by &quot;verbatim_indent&quot;.</p> <h3>&quot;write_para&quot;</h3>
<pre>  $self-&gt;write_para('This is a paragraph');
</pre>
<p>Utility method to write a POD paragraph.</p> <h3>&quot;write_head1&quot;</h3> <h3>&quot;write_head2&quot;</h3> <h3>&quot;write_head3&quot;</h3> <h3>&quot;write_head4&quot;</h3> <h3>&quot;write_over&quot;</h3> <h3>&quot;write_item&quot;</h3> <h3>&quot;write_back&quot;</h3> <h3>&quot;write_begin&quot;</h3> <h3>&quot;write_end&quot;</h3> <h3>&quot;write_for&quot;</h3> <h3>&quot;write_encoding&quot;</h3> <h3>&quot;write_cut&quot;</h3> <h3>&quot;write_pod&quot;</h3>
<pre>  $self-&gt;write_head1($text);
</pre>
<p>Utility methods to write POD specific commands to the &quot;output_file&quot;.</p>
<p>These methods ensure the POD commands have extra newlines for compatibility with older POD parsers.</p>

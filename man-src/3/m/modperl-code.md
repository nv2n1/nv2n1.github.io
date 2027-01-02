---
title: "ModPerl::Code(3)"
name: "modperl-code"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-code/"
description: "ModPerl::Code – Generate mod_perl glue code"
---

<p>$class\::Const – Perl Interface for $class Constants</p>  <h2>CONSTANTS</h2>
<p>EOF</p>

<pre>        my $groups = $data{$class};
        for my $group (sort keys %$groups) {
            print $fh &lt;&lt;&quot;EOF&quot;;
</pre> <h3>&quot;:$group&quot;</h3>
<pre>  use $class\::Const -compile qw(:$group);
</pre>
<p>The &quot;:$group&quot; group is for XXX constants.</p>
<p>EOF</p>

<pre>            for my $const (sort @{ $groups-&gt;{$group} }) {
                print $fh &quot;=head3 C&lt;$class\::$const&gt;\n\n\n&quot;;
            }
        }
        print $fh &quot;=cut\n&quot;;
    }
}
</pre>
<p>sub generate_constants_lookup_doc { <br/> my ($data) = @_;</p>

<pre>    foreach my $class (sort keys %$Apache2::ConstantsTable) {
        my $groups = $Apache2::ConstantsTable-&gt;{$class};
        my $constants = [sort map { @$_ } values %$groups];
        constants_lookup_code_doc($constants, $class, $data);
    }
}
</pre>
<p>sub generate_constants_group_lookup_doc { <br/> my ($data) = @_;</p>

<pre>    foreach my $class (sort keys %$Apache2::ConstantsTable) {
        my $groups = $Apache2::ConstantsTable-&gt;{$class};
        constants_group_lookup_code_doc($class, $groups, $data);
    }
}
</pre>
<p>sub constants_group_lookup_code_doc { <br/> my ($class, $groups, $data) = @_; <br/> my @tags; <br/> my @code;</p>

<pre>    while (my ($group, $constants) = each %$groups) {
        $data-&gt;{$class}{$group} = [
            map {
                my @ifdef = constants_ifdef($_);
                s/^($constant_prefixes)_?//o;
                $seen_const{$class}{$_}++;
                $_;
            } @$constants
        ];
    }
}
</pre>
<p>sub constants_lookup_code_doc { <br/> my ($constants, $class, $data) = @_;</p>

<pre>    my (%switch, %alias);
    %alias = %shortcuts;
    my $postfix = lc $class;
    my $package = $class . '::';
    my $package_len = length $package;
    my $func = canon_func(qw(constants lookup), $postfix);
    for (@$constants) {
        if (s/^($constant_prefixes)(_)?//o) {
            $alias{$_} = join $2 || &quot;&quot;, $1, $_;
        }
        else {
            $alias{$_} ||= $_;
        }
        next unless /^([A-Z])/;
        push @{ $switch{$1} }, $_;
    }
    for my $key (sort keys %switch) {
        my $names = $switch{$key};
        for my $name (@$names) {
            my @ifdef = constants_ifdef($alias{$name});
            push @{ $data-&gt;{$class}{other} }, $name
                unless $seen_const{$class}{$name}
        }
    }
}
</pre>
<p>sub generate_exports { <br/> my ($self, $c_fh) = @_; <br/> require ModPerl::WrapXS; <br/> ModPerl::WrapXS-&gt;generate_exports($c_fh); }</p>
<p># src/modules/perl/*.c files needed to build APR/APR::* outside # of mod_perl.so sub src_apr_ext { <br/> return map { &quot;modperl_$_&quot; } (qw(error bucket), <br/> map { &quot;common_$_&quot; } qw(util log)); }</p>
<p>1; __END__</p> <h2>NAME</h2>
<p>ModPerl::Code - Generate mod_perl glue code</p> <h2>SYNOPSIS</h2>
<pre><code>  use ModPerl::Code ();
  my $code = ModPerl::Code-&gt;new;
  $code-&gt;generate;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functionality for generating mod_perl glue code. Reason this code is generated rather than written by hand include:</p>
<dl> 
<dt>consistency</dt> 
 
<dt>thin and clean glue code</dt> 
 
<dt>enable/disable features (without #ifdefs)</dt> 
 
<dt>adapt to changes in Apache</dt> 
 
<dt>experiment with different approaches to gluing</dt> 

</dl> <h2>AUTHOR</h2>
<p>Doug MacEachern</p>

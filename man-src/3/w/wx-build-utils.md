---
title: "Wx::build::Utils(3)"
name: "wx-build-utils"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-build-utils/"
description: "Wx::build::Utils – utility routines"
---

<p>Wx::build::Utils – utility routines</p> <h2>SUBROUTINES</h2> <h3>xs_dependencies</h3>
<pre>  my %dependencies = xs_dependencies( $mm_object, [ 'dir1', 'dir2' ] );
</pre> <h3>obj_from_src</h3>
<pre>  my @obj_files = obj_from_src( 'Foo.xs', 'bar.c', 'cpp/bar.cpp' );
</pre>
<p>Calculates the object file name from the source file name. In scalar context returns the first file.</p> <h3>write_string, write_file</h3>
<pre>  write_string( 'file', $scalar );
  write_file( 'file', $scalar );
</pre>
<p>Like File::Slurp.</p> <h3>read_file</h3>
<pre>  my $string = read_file( 'file' );
</pre> <h3>lib_file, arch_file, arch_auto_file</h3>
<pre>  my $file = lib_file( 'Foo.pm' );          # blib/lib/Foo.pm     on *nix
  my $file = lib_file( 'Foo/Bar.pm' );      # blib\lib\Foo\Bar.pm on Win32
  my $file = arch_auto_file( 'My\My.dll' ); # blib\arch\auto\My\My.dll
</pre>
<p>All input paths must be relative, output paths may be absolute.</p> <h3>path_search</h3>
<pre>  my $file = path_search( 'foo.exe' );
</pre>
<p>Searches PATH for the given executable.</p> <h3>files_with_constants</h3>
<pre>  my @files = files_with_constants;
</pre>
<p>Finds files containing constants</p> <h3>files_with_overload</h3>
<pre>  my @files = files_with_overload;
</pre>
<p>Finds files containing overloaded XS/Perl subroutines</p>

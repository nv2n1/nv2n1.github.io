---
title: "Tangram::Type::Dump(3)"
name: "tangram-type-dump"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-dump/"
description: "Tangram::Type::Dump – Handy functions for Pixie-like dumping of data"
---

<p>Tangram::Type::Dump – Handy functions for Pixie-like dumping of data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tangram::Type::Dump qw(flatten unflatten UNflatten nuke);
  use YAML qw(freeze thaw); # for instance
  my $frozen = freeze flatten($storage, $structure);
  # optional - remove circular references from flattened
  # structure so that it is freed up properly.
  nuke $frozen;
  # save frozen somewhere...
  # restore, but don't load objects straight away
  my $reconstituted = unflatten($storage, thaw $frozen);
  # restore, loading objects immediately
  my $original = UNflatten($storage, $frozen);
  # Alternative, quickly marshall a structure for saving
  my $structure;
  flatten($storage, $structure);
  # ... do something with it ...
  # restore to former glory; note that Tangram's cache will
  # prevent unnecessary DB access.
  unflatten($storage, $structure);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains functions for traversing data structures which are <i>not</i> Tangram-registered objects, and replacing all the Tangram objects found with `Mementos'.</p>
<p>When a similar data structure is fed back into the reversal function, the mementos are filled with on-demand references to the real objects.</p>
<p>All these functions operate <b>in place</b> for maximum efficiency.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>flatten($storage, </b><b>$structure</b><b>)</b></dt> 
<dd>Traverses the structure <b></b><b>$structure</b><b></b>, and replaces all the known (ie, already inserted) Tangram objects with references to them</dd> 
<dt><b>unflatten($storage, </b><b>$structure</b><b>)</b></dt> 
<dd>Performs the logical opposite of <b>flatten</b>, but only insofar as a `normal' user is concerned. `Normal' users, of course, don't care that the data structure is being loaded from the database as they use it :).</dd>
</dl> <h2>BUGS</h2>
<p>Should this module just be an extension to Tangram::Storage ?</p> <h2>AUTHOR</h2>
<p>Sam Vilain, samv@cpan.org. All rights reserved. This code is free software; you can use and/or modify it under the same terms as Perl itself.</p>

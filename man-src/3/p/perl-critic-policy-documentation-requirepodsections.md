---
title: "Perl::Critic::Policy::Documentation::RequirePodSections(3)"
name: "perl-critic-policy-documentation-requirepodsections"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-requirepodsections/"
description: "Perl::Critic::Policy::Documentation::RequirePodSections – Organize your POD into the customary sections."
---

<p>Perl::Critic::Policy::Documentation::RequirePodSections – Organize your POD into the customary sections.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>This Policy requires your POD to contain certain &quot;=head1&quot; sections. If the file doesn't contain any POD at all, then this Policy does not apply. Tools like Module::Starter make it really easy to ensure that every module has the same documentation framework, and they can save you lots of keystrokes.</p> <h2>DEFAULTS</h2>
<p>Different POD sections are required, depending on whether the file is a library or program (which is determined by the presence or absence of a perl shebang line).</p>

<pre>                Default Required POD Sections
    Perl Libraries                     Perl Programs
    -----------------------------      ---------------------
    NAME                               NAME
    VERSION
    SYNOPSIS                           USAGE
    DESCRIPTION                        DESCRIPTION
    SUBROUTINES/METHODS                REQUIRED ARGUMENTS
                                       OPTIONS
    DIAGNOSTICS                        DIAGNOSTICS
                                       EXIT STATUS
    CONFIGURATION AND ENVIRONMENT      CONFIGURATION
    DEPENDENCIES                       DEPENDENCIES
    INCOMPATIBILITIES                  INCOMPATIBILITIES
    BUGS AND LIMITATIONS               BUGS AND LIMITATIONS
    AUTHOR                             AUTHOR
    LICENSE AND COPYRIGHT              LICENSE AND COPYRIGHT
</pre> <h2>CONFIGURATION</h2>
<p>The default sections above are derived from Damian Conway's <i>Perl</i> <i>Best Practices</i> book. Since the book has been published, Conway has released Module::Starter::PBP, which has different names for some of the sections, and adds some more. Also, the book and module use Australian spelling, while the authors of this module have previously used American spelling. To sort this all out, there are a couple of options that can be used: &quot;source&quot; and &quot;language&quot;.</p>
<p>The &quot;source&quot; option has two generic values, &quot;book&quot; and &quot;module_starter_pbp&quot;, and two version-specific values, &quot;book_first_edition&quot; and &quot;module_starter_pbp_0_0_3&quot;. Currently, the generic values map to the corresponding version-specific values, but may change as new versions of the book and module are released, so use these if you want to keep up with the latest and greatest. If you want things to remain stable, use the version-specific values.</p>
<p>The &quot;language&quot; option has a default, unnamed value but also accepts values of &quot;en_AU&quot; and &quot;en_US&quot;. The reason the unnamed value exists is because the default values for programs don't actually match the book, even taking spelling into account, i.e. &quot;CONFIGURATION&quot; instead of &quot;CONFIGURATION AND ENVIRONMENT&quot;, the removal of &quot;VERSION&quot;, and the addition of &quot;EXIT STATUS&quot;. To get precisely the sections as specified in the book, put the following in your <i>.perlcriticrc</i> file:</p>

<pre>    [Documentation::RequirePodSections]
    source   = book_first_edition
    language = en_AU
</pre>
<p>If you want to use</p>

<pre>    [Documentation::RequirePodSections]
    source   = module_starter_pbp
    language = en_US
</pre>
<p>you will need to modify your <i>~/.module-starter/PBP/Module.pm</i> template because it is generated using Australian spelling.</p>
<p>Presently, the difference between &quot;en_AU&quot; and &quot;en_US&quot; is in how the word &quot;licence&quot; is spelled.</p>
<p>The sections required for modules and programs can be independently customized, overriding any values for &quot;source&quot; and &quot;language&quot;, by giving values for &quot;script_sections&quot; and &quot;lib_sections&quot; of a string of pipe-delimited required POD section names. An example of entries in a <i>.perlcriticrc</i> file:</p>

<pre>    [Documentation::RequirePodSections]
    lib_sections    = NAME | SYNOPSIS | BUGS AND LIMITATIONS | AUTHOR
    script_sections = NAME | USAGE | OPTIONS | EXIT STATUS | AUTHOR
</pre> <h2>LIMITATIONS</h2>
<p>Currently, this Policy does not look for the required POD sections below the &quot;=head1&quot; level. Also, it does not require the sections to appear in any particular order.</p>
<p>This Policy applies to the entire document, but can be disabled for a particular document by a &quot;## no critic (RequirePodSections)&quot; annotation anywhere between the beginning of the document and the first POD section containing a &quot;=head1&quot;, the &quot;__END__&quot; (if any), or the &quot;__DATA__&quot; (if any), whichever comes first.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>

---
title: "Perl::Critic::Utils::Constants(3)"
name: "perl-critic-utils-constants"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-utils-constants/"
description: "Perl::Critic::Utils::Constants – Global constants."
---

<p>Perl::Critic::Utils::Constants – Global constants.</p> <h2>DESCRIPTION</h2>
<p>Defines commonly used constants for Perl::Critic.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>IMPORTABLE CONSTANTS</h2>
<dl> 
<dt>$PROFILE_STRICTNESS_WARN</dt> 
 
<dt>$PROFILE_STRICTNESS_FATAL</dt> 
 
<dt>$PROFILE_STRICTNESS_QUIET</dt> 
 
<dt>$PROFILE_STRICTNESS_DEFAULT</dt> 
 
<dt>%PROFILE_STRICTNESSES</dt> 
<dd>Valid values for the &quot;-profile-strictness&quot; in perlcritic option. Determines whether recoverable problems found in a profile file appear as warnings, are fatal, or are ignored. $PROFILE_STRICTNESS_DEFAULT is set to $PROFILE_STRICTNESS_WARN. Importable via the &quot;:profile_strictness&quot; tag.</dd> 
<dt>$PROFILE_COLOR_SEVERITY_HIGHEST_DEFAULT</dt> 
<dd>Default for the -color-severity-highest option. Importable via the &quot;:color_severity&quot; tag.</dd> 
<dt>$PROFILE_COLOR_SEVERITY_HIGH_DEFAULT</dt> 
<dd>Default for the -color-severity-high option. Importable via the &quot;:color_severity&quot; tag.</dd> 
<dt>$PROFILE_COLOR_SEVERITY_MEDIUM_DEFAULT</dt> 
<dd>Default for the -color-severity-medium option. Importable via the &quot;:color_severity&quot; tag.</dd> 
<dt>$PROFILE_COLOR_SEVERITY_LOW_DEFAULT</dt> 
<dd>Default for the -color-severity-low option. Importable via the &quot;:color_severity&quot; tag.</dd> 
<dt>$PROFILE_COLOR_SEVERITY_LOWEST_DEFAULT</dt> 
<dd>Default for the -color-severity-lowest option. Importable via the &quot;:color_severity&quot; tag.</dd> 
<dt>@STRICT_EQUIVALENT_MODULES</dt> 
 
<dt>@WARNINGS_EQUIVALENT_MODULES</dt> 
<dd>As the names suggest, these are lists of modules that are equivalent to applying the strict or warnings pragma when loaded. At the moment, both lists are exactly the same. <b>Note:</b> These lists are not exhaustive; they only include the most commonly used modules. Policies that use these lists should permit configuration of additional modules.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

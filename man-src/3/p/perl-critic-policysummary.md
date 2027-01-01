---
title: "Perl::Critic::PolicySummary(3)"
name: "perl-critic-policysummary"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policysummary/"
description: "Perl::Critic::PolicySummary – Descriptions of the Policy modules included with Perl::Critic itself."
---

<p>Perl::Critic::PolicySummary – Descriptions of the Policy modules included with Perl::Critic itself.</p> <h2>DESCRIPTION</h2>
<p>The following Policy modules are distributed with Perl::Critic. (There are additional Policies that can be found in add-on distributions.) The Policy modules have been categorized according to the table of contents in Damian Conway's book <b>Perl Best Practices</b>. Since most coding standards take the form &quot;do this...&quot; or &quot;don't do that...&quot;, I have adopted the convention of naming each module &quot;RequireSomething&quot; or &quot;ProhibitSomething&quot;. Each Policy is listed here with its default severity. If you don't agree with the default severity, you can change it in your <i>.perlcriticrc</i> file (try &quot;perlcritic --profile-proto&quot; for a starting version). See the documentation of each module for its specific details.</p> <h2>POLICIES</h2> <h3>BuiltinFunctions::ProhibitBooleanGrep</h3>
<p>Use &quot;any&quot; from &quot;List::Util&quot;, &quot;List::SomeUtils&quot;, or &quot;List::MoreUtils&quot; instead of &quot;grep&quot; in boolean context. [Default severity 2]</p> <h3>BuiltinFunctions::ProhibitComplexMappings</h3>
<p>Map blocks should have a single statement. [Default severity 3]</p> <h3>BuiltinFunctions::ProhibitLvalueSubstr</h3>
<p>Use 4-argument &quot;substr&quot; instead of writing &quot;substr($foo, 2, 6) = $bar&quot;. [Default severity 3]</p> <h3>BuiltinFunctions::ProhibitReverseSortBlock</h3>
<p>Forbid $b before $a in sort blocks. [Default severity 1]</p> <h3>BuiltinFunctions::ProhibitShiftRef</h3>
<p>Prohibit &quot;\shift&quot; in code [Default severity 3]</p> <h3>BuiltinFunctions::ProhibitSleepViaSelect</h3>
<p>Use Time::HiRes instead of something like &quot;select(undef, undef, undef, .05)&quot;. [Default severity 5]</p> <h3>BuiltinFunctions::ProhibitStringyEval</h3>
<p>Write &quot;eval { my $foo; bar($foo) }&quot; instead of &quot;eval &quot;my $foo; bar($foo);&quot;&quot;. [Default severity 5]</p> <h3>BuiltinFunctions::ProhibitStringySplit</h3>
<p>Write &quot;split /-/, $string&quot; instead of &quot;split '-', $string&quot;. [Default severity 2]</p> <h3>BuiltinFunctions::ProhibitUniversalCan</h3>
<p>Write &quot;eval { $foo-&gt;can($name) }&quot; instead of &quot;UNIVERSAL::can($foo, $name)&quot;. [Default severity 3]</p> <h3>BuiltinFunctions::ProhibitUniversalIsa</h3>
<p>Write &quot;eval { $foo-&gt;isa($pkg) }&quot; instead of &quot;UNIVERSAL::isa($foo, $pkg)&quot;. [Default severity 3]</p> <h3>BuiltinFunctions::ProhibitUselessTopic</h3>
<p>Don't pass $_ to built-in functions that assume it, or to most filetest operators. [Default severity 2]</p> <h3>BuiltinFunctions::ProhibitVoidGrep</h3>
<p>Don't use &quot;grep&quot; in void contexts. [Default severity 3]</p> <h3>BuiltinFunctions::ProhibitVoidMap</h3>
<p>Don't use &quot;map&quot; in void contexts. [Default severity 3]</p> <h3>BuiltinFunctions::RequireBlockGrep</h3>
<p>Write &quot;grep { /$pattern/ } @list&quot; instead of &quot;grep /$pattern/, @list&quot;. [Default severity 4]</p> <h3>BuiltinFunctions::RequireBlockMap</h3>
<p>Write &quot;map { /$pattern/ } @list&quot; instead of &quot;map /$pattern/, @list&quot;. [Default severity 4]</p> <h3>BuiltinFunctions::RequireGlobFunction</h3>
<p>Use &quot;glob q{*}&quot; instead of &lt;*&gt;. [Default severity 5]</p> <h3>BuiltinFunctions::RequireSimpleSortBlock</h3>
<p>Sort blocks should have a single statement. [Default severity 3]</p> <h3>ClassHierarchies::ProhibitAutoloading</h3>
<p>AUTOLOAD methods should be avoided. [Default severity 3]</p> <h3>ClassHierarchies::ProhibitExplicitISA</h3>
<p>Employ &quot;use parent&quot; instead of @ISA. [Default severity 3]</p> <h3>ClassHierarchies::ProhibitOneArgBless</h3>
<p>Write &quot;bless {}, $class;&quot; instead of just &quot;bless {};&quot;. [Default severity 5]</p> <h3>CodeLayout::ProhibitHardTabs</h3>
<p>Use spaces instead of tabs. [Default severity 3]</p> <h3>CodeLayout::ProhibitParensWithBuiltins</h3>
<p>Write &quot;open $handle, $path&quot; instead of &quot;open($handle, $path)&quot;. [Default severity 1]</p> <h3>CodeLayout::ProhibitQuotedWordLists</h3>
<p>Write &quot;qw(foo bar baz)&quot; instead of &quot;('foo', 'bar', 'baz')&quot;. [Default severity 2]</p> <h3>CodeLayout::ProhibitTrailingWhitespace</h3>
<p>Don't use whitespace at the end of lines. [Default severity 1]</p> <h3>CodeLayout::RequireConsistentNewlines</h3>
<p>Use the same newline through the source. [Default severity 4]</p> <h3>CodeLayout::RequireTidyCode</h3>
<p>Must run code through perltidy. [Default severity 1]</p> <h3>CodeLayout::RequireTrailingCommas</h3>
<p>Put a comma at the end of every multi-line list declaration, including the last one. [Default severity 1]</p> <h3>ControlStructures::ProhibitCStyleForLoops</h3>
<p>Write for(0..20) instead of &quot;for($i=0; $i&lt;=20; $i++)&quot;. [Default severity 2]</p> <h3>ControlStructures::ProhibitCascadingIfElse</h3>
<p>Don't write long &quot;if-elsif-elsif-elsif-elsif...else&quot; chains. [Default severity 3]</p> <h3>ControlStructures::ProhibitDeepNests</h3>
<p>Don't write deeply nested loops and conditionals. [Default severity 3]</p> <h3>ControlStructures::ProhibitLabelsWithSpecialBlockNames</h3>
<p>Don't use labels that are the same as the special block names. [Default severity 4]</p> <h3>ControlStructures::ProhibitMutatingListFunctions</h3>
<p>Don't modify $_ in list functions. [Default severity 5]</p> <h3>ControlStructures::ProhibitNegativeExpressionsInUnlessAndUntilConditions</h3>
<p>Don't use operators like &quot;not&quot;, &quot;!~&quot;, and &quot;le&quot; within &quot;until&quot; and &quot;unless&quot;. [Default severity 3]</p> <h3>ControlStructures::ProhibitPostfixControls</h3>
<p>Write &quot;if($condition){ do_something() }&quot; instead of &quot;do_something() if $condition&quot;. [Default severity 2]</p> <h3>ControlStructures::ProhibitUnlessBlocks</h3>
<p>Write &quot;if(! $condition)&quot; instead of unless($condition). [Default severity 2]</p> <h3>ControlStructures::ProhibitUnreachableCode</h3>
<p>Don't write code after an unconditional &quot;die, exit, or next&quot;. [Default severity 4]</p> <h3>ControlStructures::ProhibitUntilBlocks</h3>
<p>Write &quot;while(! $condition)&quot; instead of until($condition). [Default severity 2]</p> <h3>ControlStructures::ProhibitYadaOperator</h3>
<p>Never use &quot;...&quot; in production code. [Default severity 4]</p> <h3>Documentation::PodSpelling</h3>
<p>Check your spelling. [Default severity 1]</p> <h3>Documentation::RequirePackageMatchesPodName</h3>
<p>The &quot;=head1 NAME&quot; section should match the package. [Default severity 1]</p> <h3>Documentation::RequirePodAtEnd</h3>
<p>All POD should be after &quot;__END__&quot;. [Default severity 1]</p> <h3>Documentation::RequirePodSections</h3>
<p>Organize your POD into the customary sections. [Default severity 2]</p> <h3>ErrorHandling::RequireCarping</h3>
<p>Use functions from Carp instead of &quot;warn&quot; or &quot;die&quot;. [Default severity 3]</p> <h3>ErrorHandling::RequireCheckingReturnValueOfEval</h3>
<p>You can't depend upon the value of $@/$EVAL_ERROR to tell whether an &quot;eval&quot; failed. [Default severity 3]</p> <h3>InputOutput::ProhibitBacktickOperators</h3>
<p>Discourage stuff like &quot;@files = `ls $directory`&quot;. [Default severity 3]</p> <h3>InputOutput::ProhibitBarewordDirHandles</h3>
<p>Write &quot;opendir my $dh, $dirname;&quot; instead of &quot;opendir DH, $dirname;&quot;. [Default severity 5]</p> <h3>InputOutput::ProhibitBarewordFileHandles</h3>
<p>Write &quot;open my $fh, q{&lt;}, $filename;&quot; instead of &quot;open FH, q{&lt;}, $filename;&quot;. [Default severity 5]</p> <h3>InputOutput::ProhibitExplicitStdin</h3>
<p>Use &quot;&lt;&gt;&quot; or &quot;&lt;ARGV&gt;&quot; or a prompting module instead of &quot;&lt;STDIN&gt;&quot;. [Default severity 4]</p> <h3>InputOutput::ProhibitInteractiveTest</h3>
<p>Use <b>prompt()</b> instead of -t. [Default severity 5]</p> <h3>InputOutput::ProhibitJoinedReadline</h3>
<p>Use &quot;local $/ = undef&quot; or Path::Tiny instead of joined readline. [Default severity 3]</p> <h3>InputOutput::ProhibitOneArgSelect</h3>
<p>Never write select($fh). [Default severity 4]</p> <h3>InputOutput::ProhibitReadlineInForLoop</h3>
<p>Write &quot;while( $line = &lt;&gt; ){...}&quot; instead of &quot;for(&lt;&gt;){...}&quot;. [Default severity 4]</p> <h3>InputOutput::ProhibitTwoArgOpen</h3>
<p>Write &quot;open $fh, q{&lt;}, $filename;&quot; instead of &quot;open $fh, &quot;&lt;$filename&quot;;&quot;. [Default severity 5]</p> <h3>InputOutput::RequireBracedFileHandleWithPrint</h3>
<p>Write &quot;print {$FH} $foo, $bar;&quot; instead of &quot;print $FH $foo, $bar;&quot;. [Default severity 1]</p> <h3>InputOutput::RequireBriefOpen</h3>
<p>Close filehandles as soon as possible after opening them. [Default severity 4]</p> <h3>InputOutput::RequireCheckedClose</h3>
<p>Write &quot;my $error = close $fh;&quot; instead of &quot;close $fh;&quot;. [Default severity 2]</p> <h3>InputOutput::RequireCheckedOpen</h3>
<p>Write &quot;my $error = open $fh, $mode, $filename;&quot; instead of &quot;open $fh, $mode, $filename;&quot;. [Default severity 3]</p> <h3>InputOutput::RequireCheckedSyscalls</h3>
<p>Return value of flagged function ignored. [Default severity 1]</p> <h3>InputOutput::RequireEncodingWithUTF8Layer</h3>
<p>Write &quot;open $fh, q{&lt;:encoding(UTF-8)}, $filename;&quot; instead of &quot;open $fh, q{&lt;:utf8}, $filename;&quot;. [Default severity 5]</p> <h3>Miscellanea::ProhibitFormats</h3>
<p>Do not use &quot;format&quot;. [Default severity 3]</p> <h3>Miscellanea::ProhibitTies</h3>
<p>Do not use &quot;tie&quot;. [Default severity 2]</p> <h3>Miscellanea::ProhibitUnrestrictedNoCritic</h3>
<p>Forbid a bare &quot;## no critic&quot; [Default severity 3]</p> <h3>Miscellanea::ProhibitUselessNoCritic</h3>
<p>Remove ineffective &quot;## no critic&quot; annotations. [Default severity 2]</p> <h3>Modules::ProhibitAutomaticExportation</h3>
<p>Export symbols via @EXPORT_OK or %EXPORT_TAGS instead of @EXPORT. [Default severity 4]</p> <h3>Modules::ProhibitConditionalUseStatements</h3>
<p>Avoid putting conditional logic around compile-time includes. [Default severity 3]</p> <h3>Modules::ProhibitEvilModules</h3>
<p>Ban modules that aren't blessed by your shop. [Default severity 5]</p> <h3>Modules::ProhibitExcessMainComplexity</h3>
<p>Minimize complexity in code that is <b>outside</b> of subroutines. [Default severity 3]</p> <h3>Modules::ProhibitMultiplePackages</h3>
<p>Put packages (especially subclasses) in separate files. [Default severity 4]</p> <h3>Modules::RequireBarewordIncludes</h3>
<p>Write &quot;require Module&quot; instead of &quot;require 'Module.pm'&quot;. [Default severity 5]</p> <h3>Modules::RequireEndWithOne</h3>
<p>End each module with an explicitly &quot;1;&quot; instead of some funky expression. [Default severity 4]</p> <h3>Modules::RequireExplicitPackage</h3>
<p>Always make the &quot;package&quot; explicit. [Default severity 4]</p> <h3>Modules::RequireFilenameMatchesPackage</h3>
<p>Package declaration must match filename. [Default severity 5]</p> <h3>Modules::RequireNoMatchVarsWithUseEnglish</h3>
<p>&quot;use English&quot; must be passed a &quot;-no_match_vars&quot; argument. [Default severity 2]</p> <h3>Modules::RequireVersionVar</h3>
<p>Give every module a $VERSION number. [Default severity 2]</p> <h3>NamingConventions::Capitalization</h3>
<p>Distinguish different program components by case. [Default severity 1]</p> <h3>NamingConventions::ProhibitAmbiguousNames</h3>
<p>Don't use vague variable or subroutine names like 'last' or 'record'. [Default severity 3]</p> <h3>Objects::ProhibitIndirectSyntax</h3>
<p>Prohibit indirect object call syntax. [Default severity 4]</p> <h3>References::ProhibitDoubleSigils</h3>
<p>Write &quot;@{ $array_ref }&quot; instead of @$array_ref. [Default severity 2]</p> <h3>RegularExpressions::ProhibitCaptureWithoutTest</h3>
<p>Capture variable used outside conditional. [Default severity 3]</p> <h3>RegularExpressions::ProhibitComplexRegexes</h3>
<p>Split long regexps into smaller &quot;qr//&quot; chunks. [Default severity 3]</p> <h3>RegularExpressions::ProhibitEnumeratedClasses</h3>
<p>Use named character classes instead of explicit character lists. [Default severity 1]</p> <h3>RegularExpressions::ProhibitEscapedMetacharacters</h3>
<p>Use character classes for literal meta-characters instead of escapes. [Default severity 1]</p> <h3>RegularExpressions::ProhibitFixedStringMatches</h3>
<p>Use &quot;eq&quot; or hash instead of fixed-pattern regexps. [Default severity 2]</p> <h3>RegularExpressions::ProhibitSingleCharAlternation</h3>
<p>Use &quot;[abc]&quot; instead of &quot;a|b|c&quot;. [Default severity 1]</p> <h3>RegularExpressions::ProhibitUnusedCapture</h3>
<p>Only use a capturing group if you plan to use the captured value. [Default severity 3]</p> <h3>RegularExpressions::ProhibitUnusualDelimiters</h3>
<p>Use only &quot;//&quot; or &quot;{}&quot; to delimit regexps. [Default severity 1]</p> <h3>RegularExpressions::ProhibitUselessTopic</h3>
<p>Don't use $_ to match against regexes. [Default severity 2]</p> <h3>RegularExpressions::RequireBracesForMultiline</h3>
<p>Use &quot;{&quot; and &quot;}&quot; to delimit multi-line regexps. [Default severity 1]</p> <h3>RegularExpressions::RequireDotMatchAnything</h3>
<p>Always use the &quot;/s&quot; modifier with regular expressions. [Default severity 2]</p> <h3>RegularExpressions::RequireExtendedFormatting</h3>
<p>Always use the &quot;/x&quot; modifier with regular expressions. [Default severity 3]</p> <h3>RegularExpressions::RequireLineBoundaryMatching</h3>
<p>Always use the &quot;/m&quot; modifier with regular expressions. [Default severity 2]</p> <h3>Subroutines::ProhibitAmpersandSigils</h3>
<p>Don't call functions with a leading ampersand sigil. [Default severity 2]</p> <h3>Subroutines::ProhibitBuiltinHomonyms</h3>
<p>Don't declare your own &quot;open&quot; function. [Default severity 4]</p> <h3>Subroutines::ProhibitExcessComplexity</h3>
<p>Minimize complexity by factoring code into smaller subroutines. [Default severity 3]</p> <h3>Subroutines::ProhibitExplicitReturnUndef</h3>
<p>Return failure with bare &quot;return&quot; instead of &quot;return undef&quot;. [Default severity 5]</p> <h3>Subroutines::ProhibitManyArgs</h3>
<p>Too many arguments. [Default severity 3]</p> <h3>Subroutines::ProhibitNestedSubs</h3>
<p>&quot;sub never { sub correct {} }&quot;. [Default severity 5]</p> <h3>Subroutines::ProhibitReturnSort</h3>
<p>Behavior of &quot;sort&quot; is not defined if called in scalar context. [Default severity 5]</p> <h3>Subroutines::ProhibitSubroutinePrototypes</h3>
<p>Don't write &quot;sub my_function (@@) {}&quot;. [Default severity 5]</p> <h3>Subroutines::ProhibitUnusedPrivateSubroutines</h3>
<p>Prevent unused private subroutines. [Default severity 3]</p> <h3>Subroutines::ProtectPrivateSubs</h3>
<p>Prevent access to private subs in other packages. [Default severity 3]</p> <h3>Subroutines::RequireArgUnpacking</h3>
<p>Always unpack @_ first. [Default severity 4]</p> <h3>Subroutines::RequireFinalReturn</h3>
<p>End every path through a subroutine with an explicit &quot;return&quot; statement. [Default severity 4]</p> <h3>TestingAndDebugging::ProhibitNoStrict</h3>
<p>Prohibit various flavors of &quot;no strict&quot;. [Default severity 5]</p> <h3>TestingAndDebugging::ProhibitNoWarnings</h3>
<p>Prohibit various flavors of &quot;no warnings&quot;. [Default severity 4]</p> <h3>TestingAndDebugging::ProhibitProlongedStrictureOverride</h3>
<p>Don't turn off strict for large blocks of code. [Default severity 4]</p> <h3>TestingAndDebugging::RequireTestLabels</h3>
<p>Tests should all have labels. [Default severity 3]</p> <h3>TestingAndDebugging::RequireUseStrict</h3>
<p>Always &quot;use strict&quot;. [Default severity 5]</p> <h3>TestingAndDebugging::RequireUseWarnings</h3>
<p>Always &quot;use warnings&quot;. [Default severity 4]</p> <h3>ValuesAndExpressions::ProhibitCommaSeparatedStatements</h3>
<p>Don't use the comma operator as a statement separator. [Default severity 4]</p> <h3>ValuesAndExpressions::ProhibitComplexVersion</h3>
<p>Prohibit version values from outside the module. [Default severity 3]</p> <h3>ValuesAndExpressions::ProhibitConstantPragma</h3>
<p>Don't &quot;use constant FOO =&gt; 15&quot;. [Default severity 4]</p> <h3>ValuesAndExpressions::ProhibitEmptyQuotes</h3>
<p>Write &quot;q{}&quot; instead of ''. [Default severity 2]</p> <h3>ValuesAndExpressions::ProhibitEscapedCharacters</h3>
<p>Write &quot;\N{DELETE}&quot; instead of &quot;\x7F&quot;, etc. [Default severity 2]</p> <h3>ValuesAndExpressions::ProhibitImplicitNewlines</h3>
<p>Use concatenation or HEREDOCs instead of literal line breaks in strings. [Default severity 3]</p> <h3>ValuesAndExpressions::ProhibitInterpolationOfLiterals</h3>
<p>Always use single quotes for literal strings. [Default severity 1]</p> <h3>ValuesAndExpressions::ProhibitLeadingZeros</h3>
<p>Write oct(755) instead of 0755. [Default severity 5]</p> <h3>ValuesAndExpressions::ProhibitLongChainsOfMethodCalls</h3>
<p>Long chains of method calls indicate tightly coupled code. [Default severity 2]</p> <h3>ValuesAndExpressions::ProhibitMagicNumbers</h3>
<p>Don't use values that don't explain themselves. [Default severity 2]</p> <h3>ValuesAndExpressions::ProhibitMismatchedOperators</h3>
<p>Don't mix numeric operators with string operands, or vice-versa. [Default severity 3]</p> <h3>ValuesAndExpressions::ProhibitMixedBooleanOperators</h3>
<p>Write &quot; !$foo &amp;&amp; $bar || $baz &quot; instead of &quot; not $foo &amp;&amp; $bar or $baz&quot;. [Default severity 4]</p> <h3>ValuesAndExpressions::ProhibitNoisyQuotes</h3>
<p>Use &quot;q{}&quot; or &quot;qq{}&quot; instead of quotes for awkward-looking strings. [Default severity 2]</p> <h3>ValuesAndExpressions::ProhibitQuotesAsQuotelikeOperatorDelimiters</h3>
<p>Don't use quotes (&quot;'&quot;, &quot;&quot;&quot;, &quot;`&quot;) as delimiters for the quote-like operators. [Default severity 3]</p> <h3>ValuesAndExpressions::ProhibitSpecialLiteralHeredocTerminator</h3>
<p>Don't write &quot; print &lt;&lt;'__END__' &quot;. [Default severity 3]</p> <h3>ValuesAndExpressions::ProhibitVersionStrings</h3>
<p>Don't use strings like &quot;v1.4&quot; or 1.4.5 when including other modules. [Default severity 3]</p> <h3>ValuesAndExpressions::RequireConstantVersion</h3>
<p>Require $VERSION to be a constant rather than a computed value. [Default severity 2]</p> <h3>ValuesAndExpressions::RequireInterpolationOfMetachars</h3>
<p>Warns that you might have used single quotes when you really wanted double-quotes. [Default severity 1]</p> <h3>ValuesAndExpressions::RequireNumberSeparators</h3>
<p>Write &quot; 141_234_397.0145 &quot; instead of  141234397.0145 . [Default severity 2]</p> <h3>ValuesAndExpressions::RequireQuotedHeredocTerminator</h3>
<p>Write &quot; print &lt;&lt;'THE_END' &quot; or &quot; print &lt;&lt;&quot;THE_END&quot; &quot;. [Default severity 3]</p> <h3>ValuesAndExpressions::RequireUpperCaseHeredocTerminator</h3>
<p>Write &quot; &lt;&lt;'THE_END'; &quot; instead of &quot; &lt;&lt;'theEnd'; &quot;. [Default severity 2]</p> <h3>Variables::ProhibitAugmentedAssignmentInDeclaration</h3>
<p>Do not write &quot; my $foo .= 'bar'; &quot;. [Default severity 4]</p> <h3>Variables::ProhibitConditionalDeclarations</h3>
<p>Do not write &quot; my $foo = $bar if $baz; &quot;. [Default severity 5]</p> <h3>Variables::ProhibitEvilVariables</h3>
<p>Ban variables that aren't blessed by your shop. [Default severity 5]</p> <h3>Variables::ProhibitLocalVars</h3>
<p>Use &quot;my&quot; instead of &quot;local&quot;, except when you have to. [Default severity 2]</p> <h3>Variables::ProhibitMatchVars</h3>
<p>Avoid &quot;$`&quot;, $&amp;, &quot;$'&quot; and their English equivalents. [Default severity 4]</p> <h3>Variables::ProhibitPackageVars</h3>
<p>Eliminate globals declared with &quot;our&quot; or &quot;use vars&quot;. [Default severity 3]</p> <h3>Variables::ProhibitPerl4PackageNames</h3>
<p>Use double colon (::) to separate package name components instead of single quotes ('). [Default severity 2]</p> <h3>Variables::ProhibitPunctuationVars</h3>
<p>Write $EVAL_ERROR instead of $@. [Default severity 2]</p> <h3>Variables::ProhibitReusedNames</h3>
<p>Do not reuse a variable name in a lexical scope [Default severity 3]</p> <h3>Variables::ProhibitUnusedVariables</h3>
<p>Don't ask for storage you don't need. [Default severity 3]</p> <h3>Variables::ProtectPrivateVars</h3>
<p>Prevent access to private vars in other packages. [Default severity 3]</p> <h3>Variables::RequireInitializationForLocalVars</h3>
<p>Write &quot;local $foo = $bar;&quot; instead of just &quot;local $foo;&quot;. [Default severity 3]</p> <h3>Variables::RequireLexicalLoopIterators</h3>
<p>Write &quot;for my $element (@list) {...}&quot; instead of &quot;for $element (@list) {...}&quot;. [Default severity 5]</p> <h3>Variables::RequireLocalizedPunctuationVars</h3>
<p>Magic variables should be assigned as &quot;local&quot;. [Default severity 4]</p> <h3>Variables::RequireNegativeIndices</h3>
<p>Negative array index should be used. [Default severity 4]</p> <h2>VERSION</h2>
<p>This is part of Perl::Critic version 1.126.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

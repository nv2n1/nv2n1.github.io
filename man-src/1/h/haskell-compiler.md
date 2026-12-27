---
title: "haskell-compiler(1)"
name: "haskell-compiler"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haskell-compiler/"
description: "ghc – the Glasgow Haskell Compiler"
---

<p>ghc – the Glasgow Haskell Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>ghc [option|filename]
ghci [option|filename]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ghc</b> and <b>ghci</b> commands. Note that <b>ghci</b> is not yet available on all architectures. Extensive documentation is available in various other formats including PDF &lt;https://downloads.haskell.org/ghc/latest/docs/users_guide.pdf&gt; and HTML &lt;https://downloads.haskell.org/ghc/latest/docs/html/&gt;.</p>
<p>Each of GHC's command line options is classified as either <i>static</i> or <i>dynamic</i>. A static flag may only be specified on the command line, whereas a dynamic flag may also be given in an <b>OPTIONS</b> pragma in a source file or set from the GHCi command-line with <b>:set</b> .</p>
<p>As a rule of thumb, all the language options are dynamic, as are the warning options and the debugging options.</p>
<p>The rest are static, with the notable exceptions of <b>-v</b>, <b>-cpp</b>, <b>-fasm</b>, <b>-fvia-C</b>, <b>-fllvm</b>, and <b>-#include</b>. The OPTIONS sections lists the status of each flag.</p>
<p>Common suffixes of file names for Haskell are:</p> <dl> 
<dt><b><b>.hs</b></b></dt> 
<dd>Haskell source code; preprocess, compile</dd> 
<dt><b><b>.lhs</b></b></dt> 
<dd>literate Haskell source; unlit, preprocess, compile</dd> 
<dt><b><b>.hi</b></b></dt> 
<dd>Interface file; contains information about exported symbols</dd> 
<dt><b><b>.hc</b></b></dt> 
<dd>intermediate C files</dd> 
<dt><b><b>.⟨way⟩_o</b></b></dt> 
<dd>object files for &quot;way&quot; ⟨way⟩; common ways are:</dd>
</dl> <dl> 
<dt><b><b>dyn</b></b></dt> 
<dd>dynamically-linked</dd> 
<dt><b><b>p</b></b></dt> 
<dd>built with profiling</dd>
</dl>
<dl> 
<dt><b><b>.⟨way⟩_hi</b></b></dt> 
<dd>interface files for &quot;way&quot; ⟨way⟩; common ways are:</dd>
</dl><h2>OPTIONS</h2>
<dl> 
<dt><b>Code generation</b></dt> 
<dd><b>-dynamic-too</b> <b>-fasm</b> <b>-fllvm</b> <b>-fbyte-code</b> <b>-fbyte-code-and-object-code</b> <b>-fexpose-internal-symbols</b> <b>-fexternal-dynamic-refs</b> <b>-fllvm</b> <b>-fasm</b> <b>-fno-code</b> <b>-fobject-code</b> <b>-fPIC</b> <b>-fPIE</b> <b>-fprefer-byte-code</b> <b>-fwrite-if-simplified-core</b> <b>-fwrite-interface</b></dd> 
<dt><b>Debugging the compiler</b></dt> 
<dd><b>-dasm-lint</b> <b>-dcmm-lint</b> <b>-dcore-lint</b> <b>-ddisable-js-c-sources</b> <b>-ddisable-js-minifier</b> <b>-ddump-asm</b> <b>-ddump-asm-conflicts</b> <b>-ddump-asm-liveness</b> <b>-ddump-asm-native</b> <b>-ddump-asm-regalloc</b> <b>-ddump-asm-regalloc-stages</b> <b>-ddump-asm-stats</b> <b>-ddump-bcos</b> <b>-ddump-c-backend</b> <b>-ddump-call-arity</b> <b>-ddump-cfg-weights</b> <b>-ddump-cmm</b> <b>-ddump-cmm-caf</b> <b>-ddump-cmm-cbe</b> <b>-ddump-cmm-cfg</b> <b>-ddump-cmm-cps</b> <b>-ddump-cmm-from-stg</b> <b>-ddump-cmm-info</b> <b>-ddump-cmm-opt</b> <b>-ddump-cmm-proc</b> <b>-ddump-cmm-procmap</b> <b>-ddump-cmm-raw</b> <b>-ddump-cmm-sink</b> <b>-ddump-cmm-sp</b> <b>-ddump-cmm-split</b> <b>-ddump-cmm-switch</b> <b>-ddump-cmm-thread-sanitizer</b> <b>-ddump-cmm-verbose</b> <b>-ddump-cmm-verbose-by-proc</b> <b>-ddump-core-stats</b> <b>-ddump-cpr-signatures</b> <b>-ddump-cpranal</b> <b>-ddump-cs-trace</b> <b>-ddump-cse</b> <b>-ddump-debug</b> <b>-ddump-deriv</b> <b>-ddump-dmd-signatures</b> <b>-ddump-dmdanal</b> <b>-ddump-ds</b> <b>-ddump-ds-preopt</b> <b>-ddump-ec-trace</b> <b>-ddump-exitify</b> <b>-ddump-faststrings</b> <b>-ddump-file-prefix=⟨str⟩</b> <b>-ddump-float-in</b> <b>-ddump-foreign</b> <b>-ddump-full-laziness</b> <b>-ddump-float-out</b> <b>-ddump-hie</b> <b>-ddump-hpc</b> <b>-ddump-if-trace</b> <b>-ddump-inlinings</b> <b>-ddump-js</b> <b>-ddump-json</b> <b>-ddump-late-cc</b> <b>-ddump-liberate-case</b> <b>-ddump-llvm</b> <b>-ddump-mod-map</b> <b>-ddump-occur-anal</b> <b>-ddump-opt-cmm</b> <b>-ddump-parsed</b> <b>-ddump-parsed-ast</b> <b>-ddump-prep</b> <b>-ddump-rn</b> <b>-ddump-rn-ast</b> <b>-ddump-rn-stats</b> <b>-ddump-rn-trace</b> <b>-ddump-rtti</b> <b>-ddump-rule-firings</b> <b>-ddump-rule-rewrites</b> <b>-ddump-rules</b> <b>-ddump-simpl</b> <b>-ddump-simpl-iterations</b> <b>-ddump-simpl-stats</b> <b>-ddump-simpl-trace</b> <b>-ddump-spec</b> <b>-ddump-spec-constr</b> <b>-ddump-splices</b> <b>-ddump-static-argument-transformation</b> <b>-ddump-stg</b> <b>-ddump-stg-cg</b> <b>-ddump-stg-final</b> <b>-ddump-stg-from-core</b> <b>-ddump-stg-tags</b> <b>-ddump-stg-unarised</b> <b>-ddump-str-signatures</b> <b>-ddump-stranal</b> <b>-ddump-tc</b> <b>-ddump-tc-ast</b> <b>-ddump-tc-trace</b> <b>-ddump-ticked</b> <b>-ddump-timings</b> <b>-ddump-to-file</b> <b>-ddump-types</b> <b>-ddump-verbose-inlinings</b> <b>-ddump-view-pattern-commoning</b> <b>-ddump-worker-wrapper</b> <b>-dfaststring-stats</b> <b>-dhex-word-literals</b> <b>-dinitial-unique=⟨s⟩</b> <b>-dinline-check=⟨str⟩</b> <b>-dipe-stats</b> <b>-dkeep-comments</b> <b>-dlinear-core-lint</b> <b>-dlint</b> <b>-dno-debug-output</b> <b>-ddebug-output</b> <b>-dno-typeable-binds</b> <b>-dppr-case-as-let</b> <b>-dppr-cols=⟨n⟩</b> <b>-dppr-debug</b> <b>-dppr-user-length</b> <b>-drule-check=⟨str⟩</b> <b>-dshow-passes</b> <b>-dstg-lint</b> <b>-dsuppress-all</b> <b>-dsuppress-coercion-types</b> <b>-dsuppress-coercions</b> <b>-dsuppress-core-sizes</b> <b>-dsuppress-idinfo</b> <b>-dsuppress-module-prefixes</b> <b>-dsuppress-stg-free-vars</b> <b>-dsuppress-stg-reps</b> <b>-dsuppress-ticks</b> <b>-dsuppress-timestamps</b> <b>-dsuppress-type-applications</b> <b>-dsuppress-type-signatures</b> <b>-dsuppress-unfoldings</b> <b>-dsuppress-uniques</b> <b>-dsuppress-var-kinds</b> <b>-dtag-inference-checks</b> <b>-dth-dec-file</b> <b>-dunique-increment=⟨i⟩</b> <b>-dverbose-core2core</b> <b>-dverbose-stg2stg</b> <b>-falignment-sanitisation</b> <b>-fcatch-nonexhaustive-cases</b> <b>-fcheck-prim-bounds</b> <b>-fcmm-thread-sanitizer</b> <b>-fdistinct-constructor-tables</b> <b>-fdump-with-ways</b> <b>-finfo-table-map</b> <b>-finfo-table-map-with-fallback</b> <b>-fno-info-table-map-with-fallback</b> <b>-finfo-table-map-with-stack</b> <b>-fno-info-table-map-with-stack</b> <b>-fllvm-fill-undef-with-garbage</b> <b>-fno-info-table-map-with-fallback</b> <b>-finfo-table-map-with-fallback</b> <b>-fno-info-table-map-with-stack</b> <b>-finfo-table-map-with-stack</b> <b>-forig-thunk-info</b> <b>-fproc-alignment</b> <b>-funoptimized-core-for-interpreter</b> <b>-fno-unoptimized-core-for-interpreter</b> <b>-g</b> <b>-g⟨n⟩</b></dd> 
<dt><b>C pre-processor</b></dt> 
<dd><b>-cpp</b> <b>-D⟨symbol⟩[=⟨value⟩]</b> <b>-U⟨symbol⟩</b> <b>-I⟨dir⟩</b> <b>-U⟨symbol⟩</b></dd> 
<dt><b>Finding imports</b></dt> 
<dd><b>-i</b> <b>-i⟨dir⟩[:⟨dir⟩]*</b></dd> 
<dt><b>Interactive mode</b></dt> 
<dd><b>-fbreak-on-error</b> <b>-fno-break-on-error</b> <b>-fbreak-on-exception</b> <b>-fno-break-on-exception</b> <b>-fbreak-points</b> <b>-fno-break-points</b> <b>-fghci-hist-size=⟨n⟩</b> <b>-fghci-leak-check</b> <b>-fno-ghci-leak-check</b> <b>-fimplicit-import-qualified</b> <b>-fno-implicit-import-qualified</b> <b>-flocal-ghci-history</b> <b>-fno-local-ghci-history</b> <b>-fno-it</b> <b>-fno-no-it</b> <b>-fprint-bind-result</b> <b>-fno-print-bind-result</b> <b>-fprint-evld-with-show</b> <b>-fshow-loaded-modules</b> <b>-ghci-script</b> <b>-ignore-dot-ghci</b> <b>-no-ignore-dot-ghci</b> <b>-interactive-print ⟨name⟩</b></dd> 
<dt><b>Interface files</b></dt> 
<dd><b>--show-iface ⟨file⟩</b> <b>-ddump-hi</b> <b>-ddump-hi-diffs</b> <b>-ddump-minimal-imports</b></dd> 
<dt><b>Keeping intermediate files</b></dt> 
<dd><b>-keep-hc-file</b> <b>-keep-hc-files</b> <b>-keep-hi-files</b> <b>-no-keep-hi-files</b> <b>-keep-hscpp-file</b> <b>-keep-hscpp-files</b> <b>-keep-llvm-file</b> <b>-keep-llvm-files</b> <b>-keep-o-files</b> <b>-no-keep-o-files</b> <b>-keep-s-file</b> <b>-keep-s-files</b> <b>-keep-tmp-files</b></dd> 
<dt><b>Language options</b></dt> 
<dd><b>-XAllowAmbiguousTypes</b> <b>-XApplicativeDo</b> <b>-XArrows</b> <b>-XBangPatterns</b> <b>-XBinaryLiterals</b> <b>-XBlockArguments</b> <b>-XCApiFFI</b> <b>-XConstrainedClassMethods</b> <b>-XConstraintKinds</b> <b>-XCPP</b> <b>-XCUSKs</b> <b>-XDataKinds</b> <b>-XDatatypeContexts</b> <b>-XDeepSubsumption</b> <b>-XDefaultSignatures</b> <b>-XDeriveAnyClass</b> <b>-XDeriveDataTypeable</b> <b>-XDeriveFoldable</b> <b>-XDeriveFunctor</b> <b>-XDeriveGeneric</b> <b>-XDeriveLift</b> <b>-XDeriveTraversable</b> <b>-XDerivingStrategies</b> <b>-XDerivingVia</b> <b>-XDisambiguateRecordFields</b> <b>-XDuplicateRecordFields</b> <b>-XEmptyCase</b> <b>-XEmptyDataDecls</b> <b>-XEmptyDataDeriving</b> <b>-XExistentialQuantification</b> <b>-XExplicitForAll</b> <b>-XExplicitNamespaces</b> <b>-XExtendedDefaultRules</b> <b>-XExtendedLiterals</b> <b>-XFieldSelectors</b> <b>-XFlexibleContexts</b> <b>-XFlexibleInstances</b> <b>-XForeignFunctionInterface</b> <b>-XFunctionalDependencies</b> <b>-XGADTs</b> <b>-XGADTSyntax</b> <b>-XGeneralisedNewtypeDeriving</b> <b>-XGeneralizedNewtypeDeriving</b> <b>-XGHC2021</b> <b>-XGHC2024</b> <b>-XGHCForeignImportPrim</b> <b>-XHaskell2010</b> <b>-XHaskell98</b> <b>-XHexFloatLiterals</b> <b>-XImplicitParams</b> <b>-XImportQualifiedPost</b> <b>-XImpredicativeTypes</b> <b>-XIncoherentInstances</b> <b>-XInstanceSigs</b> <b>-XInterruptibleFFI</b> <b>-XKindSignatures</b> <b>-XLambdaCase</b> <b>-XLexicalNegation</b> <b>-XLiberalTypeSynonyms</b> <b>-XLinearTypes</b> <b>-XListTuplePuns</b> <b>-XMagicHash</b> <b>-XMonadComprehensions</b> <b>-XMonoLocalBinds</b> <b>-XMultiParamTypeClasses</b> <b>-XMultiWayIf</b> <b>-XNamedFieldPuns</b> <b>-XNamedWildCards</b> <b>-XNegativeLiterals</b> <b>-XNoImplicitPrelude</b> <b>-XNoMonomorphismRestriction</b> <b>-XNondecreasingIndentation</b> <b>-XNoPatternGuards</b> <b>-XNoTraditionalRecordSyntax</b> <b>-XNPlusKPatterns</b> <b>-XNullaryTypeClasses</b> <b>-XNumDecimals</b> <b>-XNumericUnderscores</b> <b>-XOverlappingInstances</b> <b>-XOverloadedLabels</b> <b>-XOverloadedLists</b> <b>-XOverloadedRecordDot</b> <b>-XOverloadedRecordUpdate</b> <b>-XOverloadedStrings</b> <b>-XPackageImports</b> <b>-XParallelListComp</b> <b>-XPartialTypeSignatures</b> <b>-XPatternSynonyms</b> <b>-XPolyKinds</b> <b>-XPostfixOperators</b> <b>-XQualifiedDo</b> <b>-XQuantifiedConstraints</b> <b>-XQuasiQuotes</b> <b>-XRank2Types</b> <b>-XRankNTypes</b> <b>-XRebindableSyntax</b> <b>-XRecordWildCards</b> <b>-XRecursiveDo</b> <b>-XRequiredTypeArguments</b> <b>-XRoleAnnotations</b> <b>-XSafe</b> <b>-XScopedTypeVariables</b> <b>-XStandaloneDeriving</b> <b>-XStandaloneKindSignatures</b> <b>-XStarIsType</b> <b>-XStaticPointers</b> <b>-XStrict</b> <b>-XStrictData</b> <b>-XTemplateHaskell</b> <b>-XTemplateHaskellQuotes</b> <b>-XTransformListComp</b> <b>-XTrustworthy</b> <b>-XTupleSections</b> <b>-XTypeAbstractions</b> <b>-XTypeApplications</b> <b>-XTypeData</b> <b>-XTypeFamilies</b> <b>-XTypeFamilyDependencies</b> <b>-XTypeInType</b> <b>-XTypeOperators</b> <b>-XTypeSynonymInstances</b> <b>-XUnboxedSums</b> <b>-XUnboxedTuples</b> <b>-XUndecidableInstances</b> <b>-XUndecidableSuperClasses</b> <b>-XUnicodeSyntax</b> <b>-XUnliftedDatatypes</b> <b>-XUnliftedFFITypes</b> <b>-XUnliftedNewtypes</b> <b>-XUnsafe</b> <b>-XViewPatterns</b></dd> 
<dt><b>Linking options</b></dt> 
<dd><b>-c</b> <b>-debug</b> <b>-dylib-install-name ⟨path⟩</b> <b>-dynamic</b> <b>-dynload</b> <b>-eventlog</b> <b>-fcompact-unwind</b> <b>-fkeep-cafs</b> <b>-flink-rts</b> <b>-fno-embed-manifest</b> <b>-fno-gen-manifest</b> <b>-fno-shared-implib</b> <b>-framework ⟨name⟩</b> <b>-framework-path ⟨dir⟩</b> <b>-fsplit-sections</b> <b>-split-sections</b> <b>-fno-split-sections</b> <b>-fuse-rpaths</b> <b>-fwhole-archive-hs-libs</b> <b>-L ⟨dir⟩</b> <b>-l ⟨lib⟩</b> <b>-main-is ⟨thing⟩</b> <b>-no-hs-main</b> <b>-no-pie</b> <b>-pie</b> <b>-no-rtsopts-suggestions</b> <b>-package ⟨name⟩</b> <b>-pie</b> <b>-no-pie</b> <b>-rdynamic</b> <b>-rtsopts[=⟨none|some|all|ignore|ignoreAll⟩]</b> <b>-shared</b> <b>-single-threaded</b> <b>-threaded</b> <b>-static</b> <b>-staticlib</b> <b>-threaded</b> <b>-single-threaded</b> <b>-with-rtsopts=⟨opts⟩</b></dd> 
<dt><b>Miscellaneous options</b></dt> 
<dd><b>-ddump-mod-cycles</b> <b>-fdefer-out-of-scope-variables</b> <b>-fno-defer-out-of-scope-variables</b> <b>-fdefer-type-errors</b> <b>-fno-defer-type-errors</b> <b>-fdefer-typed-holes</b> <b>-fno-defer-typed-holes</b> <b>-fexternal-interpreter</b> <b>-ffamily-application-cache</b> <b>-fno-family-application-cache</b> <b>-fglasgow-exts</b> <b>-fno-glasgow-exts</b> <b>-fno-safe-haskell</b> <b>-ghcversion-file ⟨path to ghcversion.h⟩</b> <b>-H ⟨size⟩</b> <b>-hidden-module ⟨module name⟩</b> <b>-j[⟨n⟩]</b> <b>-jsem</b> <b>-reexported-module ⟨module name⟩</b> <b>-this-package-name ⟨unit-id⟩</b> <b>-unit @⟨filename⟩</b> <b>-working-dir ⟨dir⟩</b></dd> 
<dt><b>Modes of operation</b></dt> 
<dd><b>--frontend ⟨module⟩</b> <b>--help</b> <b>-?</b> <b>--info</b> <b>--interactive</b> <b>--make</b> <b>--numeric-version</b> <b>--print-booter-version</b> <b>--print-build-platform</b> <b>--print-c-compiler-flags</b> <b>--print-c-compiler-link-flags</b> <b>--print-debug-on</b> <b>--print-global-package-db</b> <b>--print-have-interpreter</b> <b>--print-have-native-code-generator</b> <b>--print-host-platform</b> <b>--print-ld-flags</b> <b>--print-leading-underscore</b> <b>--print-libdir</b> <b>--print-object-splitting-supported</b> <b>--print-project-git-commit-id</b> <b>--print-project-version</b> <b>--print-rts-ways</b> <b>--print-stage</b> <b>--print-support-smp</b> <b>--print-tables-next-to-code</b> <b>--print-target-platform</b> <b>--print-unregisterised</b> <b>--run ⟨file⟩</b> <b>--show-iface ⟨file⟩</b> <b>--show-options</b> <b>--supported-extensions</b> <b>--supported-languages</b> <b>--version</b> <b>-V</b> <b>-e ⟨expr⟩</b> <b>-M</b> <b>-shared</b></dd> 
<dt><b>Individual optimizations</b></dt> 
<dd><b>-fasm-shortcutting</b> <b>-fno-asm-shortcutting</b> <b>-fbinary-blob-threshold=⟨n⟩</b> <b>-fblock-layout-cfg</b> <b>-fno-block-layout-cfg</b> <b>-fblock-layout-weightless</b> <b>-fno-block-layout-weightless</b> <b>-fblock-layout-weights</b> <b>-fcall-arity</b> <b>-fno-call-arity</b> <b>-fcase-folding</b> <b>-fno-case-folding</b> <b>-fcase-merge</b> <b>-fno-case-merge</b> <b>-fcmm-control-flow</b> <b>-fno-cmm-control-flow</b> <b>-fcmm-elim-common-blocks</b> <b>-fno-cmm-elim-common-blocks</b> <b>-fcmm-sink</b> <b>-fno-cmm-sink</b> <b>-fcmm-static-pred</b> <b>-fno-cmm-static-pred</b> <b>-fcore-constant-folding</b> <b>-fno-core-constant-folding</b> <b>-fcpr-anal</b> <b>-fno-cpr-anal</b> <b>-fcross-module-specialise</b> <b>-fno-cross-module-specialise</b> <b>-fcse</b> <b>-fno-cse</b> <b>-fdicts-cheap</b> <b>-fno-dicts-cheap</b> <b>-fdicts-strict</b> <b>-fno-dicts-strict</b> <b>-fdmd-tx-dict-sel</b> <b>-fno-dmd-tx-dict-sel</b> <b>-fdmd-unbox-width=⟨n⟩</b> <b>-fdo-clever-arg-eta-expansion</b> <b>-fno-do-clever-arg-eta-expansion</b> <b>-fdo-eta-reduction</b> <b>-fno-do-eta-reduction</b> <b>-fdo-lambda-eta-expansion</b> <b>-fno-do-lambda-eta-expansion</b> <b>-feager-blackholing</b> <b>-fenable-rewrite-rules</b> <b>-fno-enable-rewrite-rules</b> <b>-fexcess-precision</b> <b>-fno-excess-precision</b> <b>-fexitification</b> <b>-fno-exitification</b> <b>-fexpose-all-unfoldings</b> <b>-fno-expose-all-unfoldings</b> <b>-ffloat-in</b> <b>-fno-float-in</b> <b>-ffull-laziness</b> <b>-fno-full-laziness</b> <b>-ffun-to-thunk</b> <b>-fno-fun-to-thunk</b> <b>-fignore-asserts</b> <b>-fno-ignore-asserts</b> <b>-fignore-interface-pragmas</b> <b>-fno-ignore-interface-pragmas</b> <b>-finline-generics</b> <b>-fno-inline-generics</b> <b>-finline-generics-aggressively</b> <b>-fno-inline-generics-aggressively</b> <b>-finter-module-far-jumps</b> <b>-fno-inter-module-far-jumps</b> <b>-fkeep-auto-rules</b> <b>-fno-keep-auto-rules</b> <b>-flate-dmd-anal</b> <b>-fno-late-dmd-anal</b> <b>-flate-specialise</b> <b>-fno-late-specialise</b> <b>-fliberate-case</b> <b>-fno-liberate-case</b> <b>-fliberate-case-threshold=⟨n⟩</b> <b>-fno-liberate-case-threshold</b> <b>-fllvm-pass-vectors-in-regs</b> <b>-flocal-float-out</b> <b>-fno-local-float-out</b> <b>-flocal-float-out-top-level</b> <b>-fno-local-float-out-top-level</b> <b>-floopification</b> <b>-fno-loopification</b> <b>-fmax-forced-spec-args=⟨n⟩</b> <b>-fmax-inline-alloc-size=⟨n⟩</b> <b>-fmax-inline-memcpy-insns=⟨n⟩</b> <b>-fmax-inline-memset-insns=⟨n⟩</b> <b>-fmax-simplifier-iterations=⟨n⟩</b> <b>-fmax-uncovered-patterns=⟨n⟩</b> <b>-fmax-worker-args=⟨n⟩</b> <b>-fno-opt-coercion</b> <b>-fno-pre-inlining</b> <b>-fno-state-hack</b> <b>-fomit-interface-pragmas</b> <b>-fno-omit-interface-pragmas</b> <b>-fomit-yields</b> <b>-fno-omit-yields</b> <b>-foptimal-applicative-do</b> <b>-fno-optimal-applicative-do</b> <b>-fpedantic-bottoms</b> <b>-fno-pedantic-bottoms</b> <b>-fpolymorphic-specialisation</b> <b>-fno-polymorphic-specialisation</b> <b>-fregs-graph</b> <b>-fno-regs-graph</b> <b>-fregs-iterative</b> <b>-fno-regs-iterative</b> <b>-fsimpl-tick-factor=⟨n⟩</b> <b>-fsimplifier-phases=⟨n⟩</b> <b>-fsolve-constant-dicts</b> <b>-fno-solve-constant-dicts</b> <b>-fspec-constr</b> <b>-fno-spec-constr</b> <b>-fspec-constr-count=⟨n⟩</b> <b>-fno-spec-constr-count</b> <b>-fspec-constr-keen</b> <b>-fno-spec-constr-keen</b> <b>-fspec-constr-threshold=⟨n⟩</b> <b>-fno-spec-constr-threshold</b> <b>-fspec-eval</b> <b>-fno-spec-eval</b> <b>-fspec-eval-dictfun</b> <b>-fno-spec-eval-dictfun</b> <b>-fspecialise</b> <b>-fno-specialise</b> <b>-fspecialise-aggressively</b> <b>-fno-specialise-aggressively</b> <b>-fspecialise-incoherents</b> <b>-fno-specialise-incoherents</b> <b>-fstatic-argument-transformation</b> <b>-fno-static-argument-transformation</b> <b>-fstg-cse</b> <b>-fno-stg-cse</b> <b>-fstg-lift-lams</b> <b>-fno-stg-lift-lams</b> <b>-fstg-lift-lams-known</b> <b>-fno-stg-lift-lams-known</b> <b>-fstg-lift-lams-non-rec-args</b> <b>-fstg-lift-lams-non-rec-args-any</b> <b>-fstg-lift-lams-rec-args</b> <b>-fstg-lift-lams-rec-args-any</b> <b>-fstrictness</b> <b>-fno-strictness</b> <b>-fstrictness-before=⟨n⟩</b> <b>-funbox-small-strict-fields</b> <b>-fno-unbox-small-strict-fields</b> <b>-funbox-strict-fields</b> <b>-fno-unbox-strict-fields</b> <b>-funfolding-case-scaling=⟨n⟩</b> <b>-funfolding-case-threshold=⟨n⟩</b> <b>-funfolding-creation-threshold=⟨n⟩</b> <b>-funfolding-dict-discount=⟨n⟩</b> <b>-funfolding-fun-discount=⟨n⟩</b> <b>-funfolding-keeness-factor=⟨n⟩</b> <b>-funfolding-use-threshold=⟨n⟩</b> <b>-fworker-wrapper</b> <b>-fworker-wrapper-cbv</b></dd> 
<dt><b>Optimization levels</b></dt> 
<dd><b>-O</b> <b>-O1</b> <b>-O0</b> <b>-O0</b> <b>-O2</b> <b>-O0</b> <b>-O⟨n⟩</b> <b>-O0</b></dd> 
<dt><b>Package options</b></dt> 
<dd><b>-clear-package-db</b> <b>-distrust ⟨pkg⟩</b> <b>-distrust-all-packages</b> <b>-fpackage-trust</b> <b>-global-package-db</b> <b>-hide-all-packages</b> <b>-hide-package ⟨pkg⟩</b> <b>-ignore-package ⟨pkg⟩</b> <b>-no-auto-link-packages</b> <b>-no-global-package-db</b> <b>-no-user-package-db</b> <b>-package ⟨pkg⟩</b> <b>-package-db ⟨file⟩</b> <b>-package-env ⟨file⟩|⟨name⟩</b> <b>-package-id ⟨unit-id⟩</b> <b>-this-unit-id ⟨unit-id⟩</b> <b>-trust ⟨pkg⟩</b> <b>-user-package-db</b></dd> 
<dt><b>Phases of compilation</b></dt> 
<dd><b>--merge-objs</b> <b>-C</b> <b>-c</b> <b>-E</b> <b>-F</b> <b>-S</b> <b>-x ⟨suffix⟩</b></dd> 
<dt><b>Overriding external programs</b></dt> 
<dd><b>-pgma ⟨cmd⟩</b> <b>-pgmc ⟨cmd⟩</b> <b>-pgmCmmP ⟨cmd⟩</b> <b>-pgmcxx ⟨cmd⟩</b> <b>-pgmF ⟨cmd⟩</b> <b>-pgmi ⟨cmd⟩</b> <b>-pgminstall_name_tool ⟨cmd⟩</b> <b>-pgmJSP ⟨cmd⟩</b> <b>-pgmL ⟨cmd⟩</b> <b>-pgml ⟨cmd⟩</b> <b>-pgmlas ⟨cmd⟩</b> <b>-pgmlc ⟨cmd⟩</b> <b>-pgmlm ⟨cmd⟩</b> <b>-pgmlo ⟨cmd⟩</b> <b>-pgmotool ⟨cmd⟩</b> <b>-pgmP ⟨cmd⟩</b> <b>-pgms ⟨cmd⟩</b> <b>-pgmwindres ⟨cmd⟩</b></dd> 
<dt><b>Phase-specific options</b></dt> 
<dd><b>-opta ⟨option⟩</b> <b>-optc ⟨option⟩</b> <b>-optCmmP ⟨option⟩</b> <b>-optcxx ⟨option⟩</b> <b>-optF ⟨option⟩</b> <b>-opti ⟨option⟩</b> <b>-optJSP ⟨option⟩</b> <b>-optL ⟨option⟩</b> <b>-optl ⟨option⟩</b> <b>-optlas ⟨option⟩</b> <b>-optlc ⟨option⟩</b> <b>-optlm ⟨option⟩</b> <b>-optlo ⟨option⟩</b> <b>-optP ⟨option⟩</b> <b>-optwindres ⟨option⟩</b> <b>-pgmc-supports-no-pie</b> <b>-pgml-supports-no-pie</b></dd> 
<dt><b>Platform-specific options</b></dt> 
<dd><b>-mavx</b> <b>-mavx2</b> <b>-mavx512cd</b> <b>-mavx512er</b> <b>-mavx512f</b> <b>-mavx512pf</b> <b>-mbmi</b> <b>-mbmi2</b> <b>-mfma</b> <b>-msse</b> <b>-msse2</b> <b>-msse3</b> <b>-msse4</b> <b>-msse4.2</b></dd> 
<dt><b>Compiler plugins</b></dt> 
<dd><b>-fclear-plugins</b> <b>-fplugin-library=⟨file-path⟩;⟨unit-id⟩;⟨module⟩;⟨args⟩</b> <b>-fplugin-opt=⟨module⟩:⟨args⟩</b> <b>-fplugin-trustworthy</b> <b>-fplugin=⟨module⟩</b> <b>-hide-all-plugin-packages</b> <b>-plugin-package ⟨pkg⟩</b> <b>-plugin-package-id ⟨pkg-id⟩</b></dd> 
<dt><b>Profiling</b></dt> 
<dd><b>-auto</b> <b>-auto-all</b> <b>-caf-all</b> <b>-fno-prof-count-entries</b> <b>-fprof-count-entries</b> <b>-fprof-auto</b> <b>-fno-prof-auto</b> <b>-fprof-auto-calls</b> <b>-fno-prof-auto</b> <b>-fprof-auto-exported</b> <b>-fno-prof-auto</b> <b>-fprof-auto-top</b> <b>-fno-prof-auto</b> <b>-fprof-cafs</b> <b>-fno-prof-cafs</b> <b>-fprof-callers=⟨name⟩</b> <b>-fprof-late</b> <b>-fno-prof-late</b> <b>-fprof-late-inline</b> <b>-fno-prof-late-inline</b> <b>-fprof-late-overloaded</b> <b>-fno-prof-late-overloaded</b> <b>-fprof-late-overloaded-calls</b> <b>-fno-prof-late-overloaded-calls</b> <b>-fprof-manual</b> <b>-fno-prof-manual</b> <b>-no-auto</b> <b>-no-auto-all</b> <b>-no-caf-all</b> <b>-prof</b> <b>-ticky</b> <b>-ticky-allocd</b> <b>-ticky-ap-thunk</b> <b>-ticky-dyn-thunk</b> <b>-ticky-LNE</b> <b>-ticky-tag-checks</b></dd> 
<dt><b>Program coverage</b></dt> 
<dd><b>-fhpc</b> <b>-hpcdir⟨dir⟩</b></dd> 
<dt><b>Recompilation checking</b></dt> 
<dd><b>-exclude-module=⟨file⟩</b> <b>-fforce-recomp</b> <b>-fno-force-recomp</b> <b>-fignore-hpc-changes</b> <b>-fno-ignore-hpc-changes</b> <b>-fignore-optim-changes</b> <b>-fno-ignore-optim-changes</b> <b>-include-cpp-deps</b> <b>-include-pkg-deps</b></dd> 
<dt><b>Redirecting output</b></dt> 
<dd><b>-dep-makefile ⟨file⟩</b> <b>-dep-suffix ⟨suffix⟩</b> <b>-dumpdir ⟨dir⟩</b> <b>-dynhisuf ⟨suffix⟩</b> <b>-dyno ⟨file⟩</b> <b>-dynohi ⟨file⟩</b> <b>-dynosuf ⟨suffix⟩</b> <b>-hcsuf ⟨suffix⟩</b> <b>-hidir ⟨dir⟩</b> <b>-hiedir ⟨dir⟩</b> <b>-hiesuf ⟨suffix⟩</b> <b>-hisuf ⟨suffix⟩</b> <b>-o ⟨file⟩</b> <b>-odir ⟨dir⟩</b> <b>-ohi ⟨file⟩</b> <b>-osuf ⟨suffix⟩</b> <b>-outputdir ⟨dir⟩</b> <b>-stubdir ⟨dir⟩</b></dd> 
<dt><b>Temporary files</b></dt> 
<dd><b>-tmpdir ⟨dir⟩</b></dd> 
<dt><b>Verbosity options</b></dt> 
<dd><b>-fabstract-refinement-hole-fits</b> <b>-fno-abstract-refinement-hole-fits</b> <b>-fdefer-diagnostics</b> <b>-fdiagnostics-as-json</b> <b>-fdiagnostics-color=⟨always|auto|never⟩</b> <b>-fdiagnostics-show-caret</b> <b>-fno-diagnostics-show-caret</b> <b>-ferror-spans</b> <b>-fhide-source-paths</b> <b>-fkeep-going</b> <b>-fmax-refinement-hole-fits=⟨n⟩</b> <b>-fno-max-refinement-hole-fits</b> <b>-fmax-relevant-binds=⟨n⟩</b> <b>-fno-max-relevant-binds</b> <b>-fmax-valid-hole-fits=⟨n⟩</b> <b>-fno-max-valid-hole-fits</b> <b>-fno-show-valid-hole-fits</b> <b>-fno-sort-valid-hole-fits</b> <b>-fsort-valid-hole-fits</b> <b>-fprint-axiom-incomps</b> <b>-fno-print-axiom-incomps</b> <b>-fprint-equality-relations</b> <b>-fno-print-equality-relations</b> <b>-fprint-error-index-links=⟨always|auto|never⟩</b> <b>-fprint-expanded-synonyms</b> <b>-fno-print-expanded-synonyms</b> <b>-fprint-explicit-coercions</b> <b>-fno-print-explicit-coercions</b> <b>-fprint-explicit-foralls</b> <b>-fno-print-explicit-foralls</b> <b>-fprint-explicit-kinds</b> <b>-fno-print-explicit-kinds</b> <b>-fprint-explicit-runtime-reps</b> <b>-fno-print-explicit-runtime-reps</b> <b>-fprint-potential-instances</b> <b>-fno-print-potential-instances</b> <b>-fprint-redundant-promotion-ticks</b> <b>-fno-print-redundant-promotion-ticks</b> <b>-fprint-typechecker-elaboration</b> <b>-fno-print-typechecker-elaboration</b> <b>-fprint-unicode-syntax</b> <b>-fno-print-unicode-syntax</b> <b>-frefinement-level-hole-fits=⟨n⟩</b> <b>-fno-refinement-level-hole-fits</b> <b>-freverse-errors</b> <b>-fno-reverse-errors</b> <b>-fshow-docs-of-hole-fits</b> <b>-fno-show-docs-of-hole-fits</b> <b>-fshow-error-context</b> <b>-fno-show-error-context</b> <b>-fshow-hole-constraints</b> <b>-fshow-hole-matches-of-hole-fits</b> <b>-fno-show-hole-matches-of-hole-fits</b> <b>-fshow-provenance-of-hole-fits</b> <b>-fno-show-provenance-of-hole-fits</b> <b>-fshow-type-app-of-hole-fits</b> <b>-fno-show-type-app-of-hole-fits</b> <b>-fshow-type-app-vars-of-hole-fits</b> <b>-fno-show-type-app-vars-of-hole-fits</b> <b>-fshow-type-of-hole-fits</b> <b>-fno-show-type-of-hole-fits</b> <b>-fsort-by-size-hole-fits</b> <b>-fno-sort-by-size-hole-fits</b> <b>-fsort-by-subsumption-hole-fits</b> <b>-fno-sort-by-subsumption-hole-fits</b> <b>-funclutter-valid-hole-fits</b> <b>-Rghc-timing</b> <b>-v</b> <b>-v⟨n⟩</b></dd> 
<dt><b>Warnings</b></dt> 
<dd><b>-fenable-th-splice-warnings</b> <b>-fno-enable-th-splice-warnings</b> <b>-fhelpful-errors</b> <b>-fno-helpful-errors</b> <b>-fmax-pmcheck-models=⟨n⟩</b> <b>-fshow-warning-groups</b> <b>-fno-show-warning-groups</b> <b>-fvia-C</b> <b>-W</b> <b>-Wno-extra</b> <b>-w</b> <b>-Wall</b> <b>-Wno-all</b> <b>-Wall-missed-specialisations</b> <b>-Wno-all-missed-specialisations</b> <b>-Wall-missed-specializations</b> <b>-Wno-all-missed-specializations</b> <b>-Wambiguous-fields</b> <b>-Wauto-orphans</b> <b>-Wbadly-staged-types</b> <b>-Wno-badly-staged-types</b> <b>-Wcompat</b> <b>-Wno-compat</b> <b>-Wcompat-unqualified-imports</b> <b>-Wno-compat-unqualified-imports</b> <b>-Wcpp-undef</b> <b>-Wdata-kinds-tc</b> <b>-Wno-data-kinds-tc</b> <b>-Wdefault</b> <b>-Wno-default</b> <b>-Wdefaulted-exception-context</b> <b>-Wnop-defaulted-exception-context</b> <b>-Wdeferred-out-of-scope-variables</b> <b>-Wno-deferred-out-of-scope-variables</b> <b>-Wdeferred-type-errors</b> <b>-Wno-deferred-type-errors</b> <b>-Wdeprecated-flags</b> <b>-Wno-deprecated-flags</b> <b>-Wdeprecated-type-abstractions</b> <b>-Wno-deprecated-type-abstractions</b> <b>-Wdeprecations</b> <b>-Wno-deprecations</b> <b>-Wderiving-defaults</b> <b>-Wno-deriving-defaults</b> <b>-Wderiving-typeable</b> <b>-Wno-deriving-typeable</b> <b>-Wdodgy-exports</b> <b>-Wno-dodgy-exports</b> <b>-Wdodgy-foreign-imports</b> <b>-Wno-dodgy-foreign-imports</b> <b>-Wdodgy-imports</b> <b>-Wno-dodgy-imports</b> <b>-Wduplicate-constraints</b> <b>-Wno-duplicate-constraints</b> <b>-Wduplicate-exports</b> <b>-Wno-duplicate-exports</b> <b>-Wempty-enumerations</b> <b>-Wno-empty-enumerations</b> <b>-Werror</b> <b>-Wwarn</b> <b>-Weverything</b> <b>-w</b> <b>-Wextended-warnings</b> <b>-Wno-extended-warnings</b> <b>-Wextra</b> <b>-Wno-extra</b> <b>-Wforall-identifier</b> <b>-Wgadt-mono-local-binds</b> <b>-Wno-gadt-mono-local-binds</b> <b>-Whi-shadowing</b> <b>-Wno-hi-shadowing</b> <b>-Widentities</b> <b>-Wno-identities</b> <b>-Wimplicit-kind-vars</b> <b>-Wno-implicit-kind-vars</b> <b>-Wimplicit-lift</b> <b>-Wno-implicit-lift</b> <b>-Wimplicit-prelude</b> <b>-Wno-implicit-prelude</b> <b>-Wimplicit-rhs-quantification</b> <b>-Wno-implicit-rhs-quantification</b> <b>-Winaccessible-code</b> <b>-Wno-inaccessible-code</b> <b>-Wincomplete-export-warnings</b> <b>-Wno-incomplete-export-warnings</b> <b>-Wincomplete-patterns</b> <b>-Wno-incomplete-patterns</b> <b>-Wincomplete-record-selectors</b> <b>-Wno-incomplete-record-selectors</b> <b>-Wincomplete-record-updates</b> <b>-Wno-incomplete-record-updates</b> <b>-Wincomplete-uni-patterns</b> <b>-Wno-incomplete-uni-patterns</b> <b>-Winconsistent-flags</b> <b>-Wno-inconsistent-flags</b> <b>-Winferred-safe-imports</b> <b>-Wno-inferred-safe-imports</b> <b>-Winline-rule-shadowing</b> <b>-Wno-inline-rule-shadowing</b> <b>-Winvalid-haddock</b> <b>-Wno-invalid-haddock</b> <b>-Wloopy-superclass-solve</b> <b>-Wno-loopy-superclass-solve</b> <b>-Wmisplaced-pragmas</b> <b>-Wno-misplaced-pragmas</b> <b>-Wmissed-extra-shared-lib</b> <b>-Wno-missed-extra-shared-lib</b> <b>-Wmissed-specialisations</b> <b>-Wno-missed-specialisations</b> <b>-Wmissed-specializations</b> <b>-Wno-missed-specializations</b> <b>-Wmissing-deriving-strategies</b> <b>-Wno-missing-deriving-strategies</b> <b>-Wmissing-export-lists</b> <b>-Wno-missing-export-lists</b> <b>-Wmissing-exported-pattern-synonym-signatures</b> <b>-Wno-missing-exported-pattern-synonym-signatures</b> <b>-Wmissing-exported-signatures</b> <b>-Wno-missing-exported-signatures</b> <b>-Wmissing-exported-sigs</b> <b>-Wno-missing-exported-sigs</b> <b>-Wmissing-fields</b> <b>-Wno-missing-fields</b> <b>-Wmissing-home-modules</b> <b>-Wno-missing-home-modules</b> <b>-Wmissing-import-lists</b> <b>-Wno-missing-import-lists</b> <b>-Wmissing-kind-signatures</b> <b>-Wno-missing-kind-signatures</b> <b>-Wmissing-local-signatures</b> <b>-Wno-missing-local-signatures</b> <b>-Wmissing-local-sigs</b> <b>-Wno-missing-local-sigs</b> <b>-Wmissing-methods</b> <b>-Wno-missing-methods</b> <b>-Wmissing-monadfail-instances</b> <b>-Wno-missing-monadfail-instances</b> <b>-Wmissing-pattern-synonym-signatures</b> <b>-Wno-missing-pattern-synonym-signatures</b> <b>-Wmissing-poly-kind-signatures</b> <b>-Wno-missing-poly-kind-signatures</b> <b>-Wmissing-role-annotations</b> <b>-Wno-role-annotations-signatures</b> <b>-Wmissing-safe-haskell-mode</b> <b>-Wno-missing-safe-haskell-mode</b> <b>-Wmissing-signatures</b> <b>-Wno-missing-signatures</b> <b>-Wmissing-space-after-bang</b> <b>-Wmonomorphism-restriction</b> <b>-Wno-monomorphism-restriction</b> <b>-Wname-shadowing</b> <b>-Wno-name-shadowing</b> <b>-Wnoncanonical-monad-instances</b> <b>-Wno-noncanonical-monad-instances</b> <b>-Wnoncanonical-monadfail-instances</b> <b>-Wno-noncanonical-monadfail-instances</b> <b>-Wnoncanonical-monoid-instances</b> <b>-Wno-noncanonical-monoid-instances</b> <b>-Wnot</b> <b>-Woperator-whitespace</b> <b>-Wno-operator-whitespace</b> <b>-Woperator-whitespace-ext-conflict</b> <b>-Wno-operator-whitespace-ext-conflict</b> <b>-Worphans</b> <b>-Wno-orphans</b> <b>-Woverflowed-literals</b> <b>-Wno-overflowed-literals</b> <b>-Woverlapping-patterns</b> <b>-Wno-overlapping-patterns</b> <b>-Wpartial-fields</b> <b>-Wno-partial-fields</b> <b>-Wpartial-type-signatures</b> <b>-Wno-partial-type-signatures</b> <b>-Wprepositive-qualified-module</b> <b>-Wno-prepositive-qualified-module</b> <b>-Wredundant-bang-patterns</b> <b>-Wno-redundant-bang-patterns</b> <b>-Wredundant-constraints</b> <b>-Wno-redundant-constraints</b> <b>-Wredundant-record-wildcards</b> <b>-Wno-redundant-record-wildcards</b> <b>-Wredundant-strictness-flags</b> <b>-Wno-redundant-strictness-flags</b> <b>-Wsafe</b> <b>-Wno-safe</b> <b>-Wsemigroup</b> <b>-Wno-semigroup</b> <b>-Wsimplifiable-class-constraints</b> <b>-Wno-simplifiable-class-constraints</b> <b>-Wstar-binder</b> <b>-Wno-star-binder</b> <b>-Wstar-is-type</b> <b>-Wno-star-is-type</b> <b>-Wtabs</b> <b>-Wno-tabs</b> <b>-Wterm-variable-capture</b> <b>-Wtrustworthy-safe</b> <b>-Wno-safe</b> <b>-Wtype-defaults</b> <b>-Wno-type-defaults</b> <b>-Wtype-equality-out-of-scope</b> <b>-Wno-type-equality-out-of-scope</b> <b>-Wtype-equality-requires-operators</b> <b>-Wno-type-equality-requires-operators</b> <b>-Wtyped-holes</b> <b>-Wno-typed-holes</b> <b>-Wunbanged-strict-patterns</b> <b>-Wno-unbanged-strict-patterns</b> <b>-Wunicode-bidirectional-format-characters</b> <b>-Wunrecognised-pragmas</b> <b>-Wno-unrecognised-pragmas</b> <b>-Wunrecognised-warning-flags</b> <b>-Wno-unrecognised-warning-flags</b> <b>-Wunsafe</b> <b>-Wno-unsafe</b> <b>-Wunsupported-calling-conventions</b> <b>-Wno-unsupported-calling-conventions</b> <b>-Wunsupported-llvm-version</b> <b>-Wno-unsupported-llvm-version</b> <b>-Wunticked-promoted-constructors</b> <b>-Wno-unticked-promoted-constructors</b> <b>-Wunused-binds</b> <b>-Wno-unused-binds</b> <b>-Wunused-do-bind</b> <b>-Wno-unused-do-bind</b> <b>-Wunused-foralls</b> <b>-Wno-unused-foralls</b> <b>-Wunused-imports</b> <b>-Wno-unused-imports</b> <b>-Wunused-local-binds</b> <b>-Wno-unused-local-binds</b> <b>-Wunused-matches</b> <b>-Wno-unused-matches</b> <b>-Wunused-packages</b> <b>-Wno-unused-packages</b> <b>-Wunused-pattern-binds</b> <b>-Wno-unused-pattern-binds</b> <b>-Wunused-record-wildcards</b> <b>-Wno-unused-record-wildcards</b> <b>-Wunused-top-binds</b> <b>-Wno-unused-top-binds</b> <b>-Wunused-type-patterns</b> <b>-Wno-unused-type-patterns</b> <b>-Wwarn</b> <b>-Werror</b> <b>-Wwarnings-deprecations</b> <b>-Wno-warnings-deprecations</b> <b>-Wwrong-do-bind</b> <b>-Wno-wrong-do-bind</b> <b>-Wx-⟨category⟩</b> <b>-Wno-x-⟨category⟩</b></dd>
</dl> <h3>Code generation</h3> <dl> 
<dt><b><b>-dynamic-too</b></b></dt> 
<dd>Build dynamic object files <i>as well as</i> static object files during compilation</dd> 
<dt><b><b>-fasm</b></b></dt> 
<dd>Use the native code generator</dd> 
<dt><b><b>-fbyte-code</b></b></dt> 
<dd>Generate byte-code</dd> 
<dt><b><b>-fbyte-code-and-object-code</b></b></dt> 
<dd>Generate object code and byte-code</dd> 
<dt><b><b>-fexpose-internal-symbols</b></b></dt> 
<dd>Produce symbols for all functions, including internal functions.</dd> 
<dt><b><b>-fexternal-dynamic-refs</b></b></dt> 
<dd>Generate code for linking against dynamic libraries</dd> 
<dt><b><b>-fllvm</b></b></dt> 
<dd>Compile using the LLVM code generator</dd> 
<dt><b><b>-fno-code</b></b></dt> 
<dd>Omit code generation</dd> 
<dt><b><b>-fobject-code</b></b></dt> 
<dd>Generate object code</dd> 
<dt><b><b>-fPIC</b></b></dt> 
<dd>Generate position-independent code (where available)</dd> 
<dt><b><b>-fPIE</b></b></dt> 
<dd>Generate code for a position-independent executable (where available)</dd> 
<dt><b><b>-fprefer-byte-code</b></b></dt> 
<dd>Use byte-code if it is available to evaluate TH splices</dd> 
<dt><b><b>-fwrite-if-simplified-core</b></b></dt> 
<dd>Write an interface file containing the simplified core of the module.</dd> 
<dt><b><b>-fwrite-interface</b></b></dt> 
<dd>Always write interface files</dd>
</dl><h3>Debugging the compiler</h3> <dl> 
<dt><b><b>-dasm-lint</b></b></dt> 
<dd>ASM pass sanity checking</dd> 
<dt><b><b>-dcmm-lint</b></b></dt> 
<dd>C-\- pass sanity checking</dd> 
<dt><b><b>-dcore-lint</b></b></dt> 
<dd>Turn on internal sanity checking</dd> 
<dt><b><b>-ddisable-js-c-sources</b></b></dt> 
<dd>Disable the link with C sources compiled to JavaScript</dd> 
<dt><b><b>-ddisable-js-minifier</b></b></dt> 
<dd>Generate pretty-printed JavaScript code instead of minified (compacted) code.</dd> 
<dt><b><b>-ddump-asm</b></b></dt> 
<dd>Dump final assembly</dd> 
<dt><b><b>-ddump-asm-conflicts</b></b></dt> 
<dd>Dump register conflicts from the register allocator.</dd> 
<dt><b><b>-ddump-asm-liveness</b></b></dt> 
<dd>Dump assembly augmented with register liveness</dd> 
<dt><b><b>-ddump-asm-native</b></b></dt> 
<dd>Dump initial assembly</dd> 
<dt><b><b>-ddump-asm-regalloc</b></b></dt> 
<dd>Dump the result of register allocation</dd> 
<dt><b><b>-ddump-asm-regalloc-stages</b></b></dt> 
<dd>Dump the build/spill stages of the <b>-fregs-graph</b> register allocator.</dd> 
<dt><b><b>-ddump-asm-stats</b></b></dt> 
<dd>Dump statistics from the register allocator.</dd> 
<dt><b><b>-ddump-bcos</b></b></dt> 
<dd>Dump interpreter byte code</dd> 
<dt><b><b>-ddump-c-backend</b></b></dt> 
<dd>Dump C code produced by the C (unregisterised) backend.</dd> 
<dt><b><b>-ddump-call-arity</b></b></dt> 
<dd>Dump output of the call arity analysis pass.</dd> 
<dt><b><b>-ddump-cfg-weights</b></b></dt> 
<dd>Dump the assumed weights of the CFG.</dd> 
<dt><b><b>-ddump-cmm</b></b></dt> 
<dd>Dump the final C-\- output</dd> 
<dt><b><b>-ddump-cmm-caf</b></b></dt> 
<dd>Dump the results of the C-\- CAF analysis pass.</dd> 
<dt><b><b>-ddump-cmm-cbe</b></b></dt> 
<dd>Dump the results of common block elimination</dd> 
<dt><b><b>-ddump-cmm-cfg</b></b></dt> 
<dd>Dump the results of the C-\- control flow optimisation pass.</dd> 
<dt><b><b>-ddump-cmm-cps</b></b></dt> 
<dd>Dump the results of the CPS pass</dd> 
<dt><b><b>-ddump-cmm-from-stg</b></b></dt> 
<dd>Dump STG-to-C-\- output</dd> 
<dt><b><b>-ddump-cmm-info</b></b></dt> 
<dd>Dump the results of the C-\- info table augmentation pass.</dd> 
<dt><b><b>-ddump-cmm-opt</b></b></dt> 
<dd>Dump the results of C-\- to C-\- optimising passes</dd> 
<dt><b><b>-ddump-cmm-proc</b></b></dt> 
<dd>Dump the results of proc-point analysis</dd> 
<dt><b><b>-ddump-cmm-procmap</b></b></dt> 
<dd>Dump the results of the C-\- proc-point map pass.</dd> 
<dt><b><b>-ddump-cmm-raw</b></b></dt> 
<dd>Dump raw C-\-</dd> 
<dt><b><b>-ddump-cmm-sink</b></b></dt> 
<dd>Dump the results of the C-\- sinking pass.</dd> 
<dt><b><b>-ddump-cmm-sp</b></b></dt> 
<dd>Dump the results of the C-\- stack layout pass.</dd> 
<dt><b><b>-ddump-cmm-split</b></b></dt> 
<dd>Dump the results of the C-\- proc-point splitting pass.</dd> 
<dt><b><b>-ddump-cmm-switch</b></b></dt> 
<dd>Dump the results of switch lowering passes</dd> 
<dt><b><b>-ddump-cmm-thread-sanitizer</b></b></dt> 
<dd>Dump the results of the C-\- ThreadSanitizer elaboration pass.</dd> 
<dt><b><b>-ddump-cmm-verbose</b></b></dt> 
<dd>Write output from main C-\- pipeline passes to files</dd> 
<dt><b><b>-ddump-cmm-verbose-by-proc</b></b></dt> 
<dd>Show output from main C-\- pipeline passes (grouped by proc)</dd> 
<dt><b><b>-ddump-core-stats</b></b></dt> 
<dd>Print a one-line summary of the size of the Core program at the end of the optimisation pipeline</dd> 
<dt><b><b>-ddump-cpr-signatures</b></b></dt> 
<dd>Dump CPR signatures</dd> 
<dt><b><b>-ddump-cpranal</b></b></dt> 
<dd>Dump CPR analysis output</dd> 
<dt><b><b>-ddump-cs-trace</b></b></dt> 
<dd>Trace constraint solver</dd> 
<dt><b><b>-ddump-cse</b></b></dt> 
<dd>Dump CSE output</dd> 
<dt><b><b>-ddump-debug</b></b></dt> 
<dd>Dump generated DWARF debug information</dd> 
<dt><b><b>-ddump-deriv</b></b></dt> 
<dd>Dump deriving output</dd> 
<dt><b><b>-ddump-dmd-signatures</b></b></dt> 
<dd>Dump top-level demand signatures</dd> 
<dt><b><b>-ddump-dmdanal</b></b></dt> 
<dd>Dump demand analysis output</dd> 
<dt><b><b>-ddump-ds</b></b></dt> 
<dd>Dump desugarer output.</dd> 
<dt><b><b>-ddump-ec-trace</b></b></dt> 
<dd>Trace exhaustiveness checker</dd> 
<dt><b><b>-ddump-exitify</b></b></dt> 
<dd>Dump output of the exitification pass.</dd> 
<dt><b><b>-ddump-faststrings</b></b></dt> 
<dd>Dump the whole FastString table when finished</dd> 
<dt><b><b>-ddump-file-prefix=⟨str⟩</b></b></dt> 
<dd>Set the prefix of the filenames used for debugging output.</dd> 
<dt><b><b>-ddump-float-in</b></b></dt> 
<dd>Dump float in output</dd> 
<dt><b><b>-ddump-foreign</b></b></dt> 
<dd>Dump <b>foreign export</b> stubs</dd> 
<dt><b><b>-ddump-full-laziness</b></b></dt> 
<dd>Dump full laziness pass output</dd> 
<dt><b><b>-ddump-hie</b></b></dt> 
<dd>Dump the hie file syntax tree</dd> 
<dt><b><b>-ddump-hpc</b></b></dt> 
<dd>An alias for <b>-ddump-ticked</b>.</dd> 
<dt><b><b>-ddump-if-trace</b></b></dt> 
<dd>Trace interface files</dd> 
<dt><b><b>-ddump-inlinings</b></b></dt> 
<dd>Dump inlinings performed by the simplifier.</dd> 
<dt><b><b>-ddump-js</b></b></dt> 
<dd>Dump final JavaScript code</dd> 
<dt><b><b>-ddump-json</b></b></dt> 
<dd><i>(deprecated)</i> Use <b>-fdiagnostics-as-json</b> instead</dd> 
<dt><b><b>-ddump-late-cc</b></b></dt> 
<dd>Dump core with late cost centres added</dd> 
<dt><b><b>-ddump-liberate-case</b></b></dt> 
<dd>Dump liberate case output</dd> 
<dt><b><b>-ddump-llvm</b></b></dt> 
<dd>Dump LLVM intermediate code.</dd> 
<dt><b><b>-ddump-mod-map</b></b></dt> 
<dd>Dump the state of the module mapping database.</dd> 
<dt><b><b>-ddump-occur-anal</b></b></dt> 
<dd>Dump occurrence analysis output</dd> 
<dt><b><b>-ddump-opt-cmm</b></b></dt> 
<dd>Dump the results of C-\- to C-\- optimising passes</dd> 
<dt><b><b>-ddump-parsed</b></b></dt> 
<dd>Dump parse tree</dd> 
<dt><b><b>-ddump-parsed-ast</b></b></dt> 
<dd>Dump parser output as a syntax tree</dd> 
<dt><b><b>-ddump-prep</b></b></dt> 
<dd>Dump prepared core</dd> 
<dt><b><b>-ddump-rn</b></b></dt> 
<dd>Dump renamer output</dd> 
<dt><b><b>-ddump-rn-ast</b></b></dt> 
<dd>Dump renamer output as a syntax tree</dd> 
<dt><b><b>-ddump-rn-stats</b></b></dt> 
<dd>Renamer stats</dd> 
<dt><b><b>-ddump-rn-trace</b></b></dt> 
<dd>Trace renamer</dd> 
<dt><b><b>-ddump-rtti</b></b></dt> 
<dd>Trace runtime type inference</dd> 
<dt><b><b>-ddump-rule-firings</b></b></dt> 
<dd>Dump rule firing info</dd> 
<dt><b><b>-ddump-rule-rewrites</b></b></dt> 
<dd>Dump detailed rule firing info</dd> 
<dt><b><b>-ddump-rules</b></b></dt> 
<dd>Dump rewrite rules</dd> 
<dt><b><b>-ddump-simpl</b></b></dt> 
<dd>Dump final simplifier output</dd> 
<dt><b><b>-ddump-simpl-iterations</b></b></dt> 
<dd>Dump output from each simplifier iteration</dd> 
<dt><b><b>-ddump-simpl-stats</b></b></dt> 
<dd>Dump simplifier stats</dd> 
<dt><b><b>-ddump-simpl-trace</b></b></dt> 
<dd>Dump trace messages in simplifier</dd> 
<dt><b><b>-ddump-spec</b></b></dt> 
<dd>Dump specialiser output</dd> 
<dt><b><b>-ddump-spec-constr</b></b></dt> 
<dd>Dump specialiser output from SpecConstr</dd> 
<dt><b><b>-ddump-splices</b></b></dt> 
<dd>Dump TH spliced expressions, and what they evaluate to</dd> 
<dt><b><b>-ddump-static-argument-transformation</b></b></dt> 
<dd>Dump static argument transformation output</dd> 
<dt><b><b>-ddump-stg</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-ddump-stg-from-core</b></dd> 
<dt><b><b>-ddump-stg-cg</b></b></dt> 
<dd>Show output after Stg2Stg</dd> 
<dt><b><b>-ddump-stg-final</b></b></dt> 
<dd>Show output of last STG pass.</dd> 
<dt><b><b>-ddump-stg-from-core</b></b></dt> 
<dd>Show CoreToStg output</dd> 
<dt><b><b>-ddump-stg-tags</b></b></dt> 
<dd>Show output of the tag inference pass.</dd> 
<dt><b><b>-ddump-stg-unarised</b></b></dt> 
<dd>Show unarised STG</dd> 
<dt><b><b>-ddump-str-signatures</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-ddump-dmd-signatures</b></dd> 
<dt><b><b>-ddump-stranal</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-ddump-dmdanal</b></dd> 
<dt><b><b>-ddump-tc</b></b></dt> 
<dd>Dump typechecker output</dd> 
<dt><b><b>-ddump-tc-ast</b></b></dt> 
<dd>Dump typechecker output as a syntax tree</dd> 
<dt><b><b>-ddump-tc-trace</b></b></dt> 
<dd>Trace typechecker</dd> 
<dt><b><b>-ddump-ticked</b></b></dt> 
<dd>Dump the code instrumented by HPC (Observing Code Coverage).</dd> 
<dt><b><b>-ddump-timings</b></b></dt> 
<dd>Dump per-pass timing and allocation statistics</dd> 
<dt><b><b>-ddump-to-file</b></b></dt> 
<dd>Dump to files instead of stdout</dd> 
<dt><b><b>-ddump-types</b></b></dt> 
<dd>Dump type signatures</dd> 
<dt><b><b>-ddump-verbose-inlinings</b></b></dt> 
<dd>Dump all considered inlinings</dd> 
<dt><b><b>-ddump-view-pattern-commoning</b></b></dt> 
<dd>Dump commoned view patterns</dd> 
<dt><b><b>-ddump-worker-wrapper</b></b></dt> 
<dd>Dump worker-wrapper output</dd> 
<dt><b><b>-dfaststring-stats</b></b></dt> 
<dd>Show statistics for fast string usage when finished</dd> 
<dt><b><b>-dhex-word-literals</b></b></dt> 
<dd>Print values of type <i>Word#</i> in hexadecimal.</dd> 
<dt><b><b>-dinitial-unique=⟨s⟩</b></b></dt> 
<dd>Start <b>UniqSupply</b> allocation from ⟨s⟩.</dd> 
<dt><b><b>-dinline-check=⟨str⟩</b></b></dt> 
<dd>Dump information about inlining decisions</dd> 
<dt><b><b>-dipe-stats</b></b></dt> 
<dd>Show statistics about IPE information</dd> 
<dt><b><b>-dkeep-comments</b></b></dt> 
<dd>Include comments in the parser. Useful in combination with <b>-ddump-parsed-ast</b>.</dd> 
<dt><b><b>-dlinear-core-lint</b></b></dt> 
<dd>Turn on internal sanity checking</dd> 
<dt><b><b>-dlint</b></b></dt> 
<dd>Enable several common internal sanity checkers</dd> 
<dt><b><b>-dno-debug-output</b></b></dt> 
<dd>Suppress unsolicited debugging output</dd> 
<dt><b><b>-dno-typeable-binds</b></b></dt> 
<dd>Don't generate bindings for Typeable methods</dd> 
<dt><b><b>-dppr-case-as-let</b></b></dt> 
<dd>Print single alternative case expressions as strict lets.</dd> 
<dt><b><b>-dppr-cols=⟨n⟩</b></b></dt> 
<dd>Set the width of debugging output. For example <b>-dppr-cols200</b></dd> 
<dt><b><b>-dppr-debug</b></b></dt> 
<dd>Turn on debug printing (more verbose)</dd> 
<dt><b><b>-dppr-user-length</b></b></dt> 
<dd>Set the depth for printing expressions in error msgs</dd> 
<dt><b><b>-drule-check=⟨str⟩</b></b></dt> 
<dd>Dump information about potential rule application</dd> 
<dt><b><b>-dshow-passes</b></b></dt> 
<dd>Print out each pass name as it happens</dd> 
<dt><b><b>-dstg-lint</b></b></dt> 
<dd>STG pass sanity checking</dd> 
<dt><b><b>-dsuppress-all</b></b></dt> 
<dd>In dumps, suppress everything (except for uniques) that is suppressible.</dd> 
<dt><b><b>-dsuppress-coercion-types</b></b></dt> 
<dd>Suppress the printing of coercion types in Core dumps to make them shorter</dd> 
<dt><b><b>-dsuppress-coercions</b></b></dt> 
<dd>Suppress the printing of coercions in Core dumps to make them shorter</dd> 
<dt><b><b>-dsuppress-core-sizes</b></b></dt> 
<dd>Suppress the printing of core size stats per binding (since 9.4)</dd> 
<dt><b><b>-dsuppress-idinfo</b></b></dt> 
<dd>Suppress extended information about identifiers where they are bound</dd> 
<dt><b><b>-dsuppress-module-prefixes</b></b></dt> 
<dd>Suppress the printing of module qualification prefixes</dd> 
<dt><b><b>-dsuppress-stg-free-vars</b></b></dt> 
<dd>Suppress the printing of closure free variable lists in STG output</dd> 
<dt><b><b>-dsuppress-stg-reps</b></b></dt> 
<dd>Suppress rep annotations on STG args.</dd> 
<dt><b><b>-dsuppress-ticks</b></b></dt> 
<dd>Suppress &quot;ticks&quot; in the pretty-printer output.</dd> 
<dt><b><b>-dsuppress-timestamps</b></b></dt> 
<dd>Suppress timestamps in dumps</dd> 
<dt><b><b>-dsuppress-type-applications</b></b></dt> 
<dd>Suppress type applications</dd> 
<dt><b><b>-dsuppress-type-signatures</b></b></dt> 
<dd>Suppress type signatures</dd> 
<dt><b><b>-dsuppress-unfoldings</b></b></dt> 
<dd>Suppress the printing of the stable unfolding of a variable at its binding site</dd> 
<dt><b><b>-dsuppress-uniques</b></b></dt> 
<dd>Suppress the printing of uniques in debug output (easier to use <b>diff</b>)</dd> 
<dt><b><b>-dsuppress-var-kinds</b></b></dt> 
<dd>Suppress the printing of variable kinds</dd> 
<dt><b><b>-dtag-inference-checks</b></b></dt> 
<dd>Affirm tag inference results are correct at runtime.</dd> 
<dt><b><b>-dth-dec-file</b></b></dt> 
<dd>Dump evaluated TH declarations into <i>*.th.hs</i> files</dd> 
<dt><b><b>-dunique-increment=⟨i⟩</b></b></dt> 
<dd>Set the increment for the generated <b>Unique</b>'s to ⟨i⟩.</dd> 
<dt><b><b>-dverbose-core2core</b></b></dt> 
<dd>Show output from each core-to-core pass</dd> 
<dt><b><b>-dverbose-stg2stg</b></b></dt> 
<dd>Show output from each STG-to-STG pass</dd> 
<dt><b><b>-falignment-sanitisation</b></b></dt> 
<dd>Compile with alignment checks for all info table dereferences.</dd> 
<dt><b><b>-fcatch-nonexhaustive-cases</b></b></dt> 
<dd>Add a default <b>error</b> alternative to case expressions without a default alternative.</dd> 
<dt><b><b>-fcheck-prim-bounds</b></b></dt> 
<dd>Instrument array primops with bounds checks.</dd> 
<dt><b><b>-fcmm-thread-sanitizer</b></b></dt> 
<dd>Enable ThreadSanitizer instrumentation of memory accesses.</dd> 
<dt><b><b>-fdistinct-constructor-tables</b></b></dt> 
<dd>Generate a fresh info table for each usage of a data constructor.</dd> 
<dt><b><b>-fdump-with-ways</b></b></dt> 
<dd>Include the tag of the enabled ways in the extension of dump files.</dd> 
<dt><b><b>-finfo-table-map</b></b></dt> 
<dd>Embed a lookup table in the generated binary which maps the address of an info table to the source position the closure originated from.</dd> 
<dt><b><b>-finfo-table-map-with-fallback</b></b></dt> 
<dd>Include info tables with no source location information in the info table map.</dd> 
<dt><b><b>-finfo-table-map-with-stack</b></b></dt> 
<dd>Include info tables for <b>STACK</b> closures in the info table map.</dd> 
<dt><b><b>-fllvm-fill-undef-with-garbage</b></b></dt> 
<dd>Intruct LLVM to fill dead STG registers with garbage</dd> 
<dt><b><b>-fno-info-table-map-with-fallback</b></b></dt> 
<dd>Omit info tables with no source location information from the info table map.</dd> 
<dt><b><b>-fno-info-table-map-with-stack</b></b></dt> 
<dd>Omit info tables for <b>STACK</b> closures from the info table map.</dd> 
<dt><b><b>-forig-thunk-info</b></b></dt> 
<dd>Generate <b>stg_orig_thunk_info</b> stack frames on thunk entry</dd> 
<dt><b><b>-fproc-alignment</b></b></dt> 
<dd>Align functions at given boundary.</dd> 
<dt><b><b>-funoptimized-core-for-interpreter</b></b></dt> 
<dd>Disable optimizations with the interpreter</dd> 
<dt><b><b>-g</b></b></dt> 
<dd>Produce DWARF debug information in compiled object files. ⟨n⟩ can be 0, 1, or 2, with higher numbers producing richer output. If ⟨n⟩ is omitted, level 2 is assumed.</dd>
</dl><h3>C pre-processor</h3> <dl> 
<dt><b><b>-cpp</b></b></dt> 
<dd>Run the C pre-processor on Haskell source files</dd> 
<dt><b><b>-D⟨symbol⟩[=⟨value⟩]</b></b></dt> 
<dd>Define a symbol in the C pre-processor</dd> 
<dt><b><b>-I⟨dir⟩</b></b></dt> 
<dd>Add ⟨dir⟩ to the directory search list for <b>#include</b> files</dd> 
<dt><b><b>-U⟨symbol⟩</b></b></dt> 
<dd>Undefine a symbol in the C pre-processor</dd>
</dl><h3>Finding imports</h3> <dl> 
<dt><b><b>-i</b></b></dt> 
<dd>Empty the import directory list</dd> 
<dt><b><b>-i⟨dir⟩[:⟨dir⟩]*</b></b></dt> 
<dd>add ⟨dir⟩, ⟨dir2⟩, etc. to import path</dd>
</dl><h3>Interactive mode</h3> <dl> 
<dt><b><b>-fbreak-on-error</b></b></dt> 
<dd>Break on uncaught exceptions and errors</dd> 
<dt><b><b>-fbreak-on-exception</b></b></dt> 
<dd>Break on any exception thrown</dd> 
<dt><b><b>-fbreak-points</b></b></dt> 
<dd>Insert breakpoints in the GHCi debugger</dd> 
<dt><b><b>-fghci-hist-size=⟨n⟩</b></b></dt> 
<dd>Set the number of entries GHCi keeps for <b>:history</b>. See The GHCi Debugger.</dd> 
<dt><b><b>-fghci-leak-check</b></b></dt> 
<dd>(Debugging only) check for space leaks when loading new modules in GHCi.</dd> 
<dt><b><b>-fimplicit-import-qualified</b></b></dt> 
<dd>Put in scope qualified identifiers for every loaded module</dd> 
<dt><b><b>-flocal-ghci-history</b></b></dt> 
<dd>Use current directory for the GHCi command history file <b>.ghci-history</b>.</dd> 
<dt><b><b>-fno-it</b></b></dt> 
<dd>No longer set the special variable <b>it</b>.</dd> 
<dt><b><b>-fprint-bind-result</b></b></dt> 
<dd>Turn on printing of binding results in GHCi</dd> 
<dt><b><b>-fprint-evld-with-show</b></b></dt> 
<dd>Instruct <b>:print</b> to use <b>Show</b> instances where possible.</dd> 
<dt><b><b>-fshow-loaded-modules</b></b></dt> 
<dd>Show the names of modules that GHCi loaded after a <b>:load</b> command.</dd> 
<dt><b><b>-ghci-script</b></b></dt> 
<dd>Read additional <b>.ghci</b> files</dd> 
<dt><b><b>-ignore-dot-ghci</b></b></dt> 
<dd>Disable reading of <b>.ghci</b> files</dd> 
<dt><b><b>-interactive-print ⟨name⟩</b></b></dt> 
<dd>Select the function to use for printing evaluated expressions in GHCi</dd>
</dl><h3>Interface files</h3> <dl> 
<dt><b><b>--show-iface ⟨file⟩</b></b></dt> 
<dd>See Modes of operation.</dd> 
<dt><b><b>-ddump-hi</b></b></dt> 
<dd>Dump the new interface to stdout</dd> 
<dt><b><b>-ddump-hi-diffs</b></b></dt> 
<dd>Show the differences vs. the old interface</dd> 
<dt><b><b>-ddump-minimal-imports</b></b></dt> 
<dd>Dump a minimal set of imports</dd>
</dl><h3>Keeping intermediate files</h3> <dl> 
<dt><b><b>-keep-hc-file</b></b></dt> 
<dd>Retain intermediate <b>.hc</b> files.</dd> 
<dt><b><b>-keep-hi-files</b></b></dt> 
<dd>Retain intermediate <b>.hi</b> files (the default).</dd> 
<dt><b><b>-keep-hscpp-file</b></b></dt> 
<dd>Retain intermediate <b>.hscpp</b> files.</dd> 
<dt><b><b>-keep-llvm-file</b></b></dt> 
<dd>Retain intermediate LLVM <b>.ll</b> files. Implies <b>-fllvm</b>.</dd> 
<dt><b><b>-keep-o-files</b></b></dt> 
<dd>Retain intermediate <b>.o</b> files (the default).</dd> 
<dt><b><b>-keep-s-file</b></b></dt> 
<dd>Retain intermediate <b>.s</b> files.</dd> 
<dt><b><b>-keep-tmp-files</b></b></dt> 
<dd>Retain all intermediate temporary files.</dd>
</dl><h3>Language options</h3> <dl> 
<dt><b><b>-XAllowAmbiguousTypes</b></b></dt> 
<dd>Allow the user to write ambiguous types, and the type inference engine to infer them.</dd> 
<dt><b><b>-XApplicativeDo</b></b></dt> 
<dd>Enable Applicative do-notation desugaring</dd> 
<dt><b><b>-XArrows</b></b></dt> 
<dd>Enable arrow notation extension</dd> 
<dt><b><b>-XBangPatterns</b></b></dt> 
<dd>Enable bang patterns.</dd> 
<dt><b><b>-XBinaryLiterals</b></b></dt> 
<dd>Enable support for binary literals.</dd> 
<dt><b><b>-XBlockArguments</b></b></dt> 
<dd>Allow <b>do</b> blocks and other constructs as function arguments.</dd> 
<dt><b><b>-XCApiFFI</b></b></dt> 
<dd>Enable the CAPI calling convention.</dd> 
<dt><b><b>-XConstrainedClassMethods</b></b></dt> 
<dd>Enable constrained class methods. Implied by <b>MultiParamTypeClasses</b>.</dd> 
<dt><b><b>-XConstraintKinds</b></b></dt> 
<dd>Enable a kind of constraints.</dd> 
<dt><b><b>-XCPP</b></b></dt> 
<dd>Enable the C preprocessor.</dd> 
<dt><b><b>-XCUSKs</b></b></dt> 
<dd>Enable detection of complete user-supplied kind signatures.</dd> 
<dt><b><b>-XDataKinds</b></b></dt> 
<dd>Enable datatype promotion.</dd> 
<dt><b><b>-XDatatypeContexts</b></b></dt> 
<dd>Allow contexts on <b>data</b> types.</dd> 
<dt><b><b>-XDeepSubsumption</b></b></dt> 
<dd>Enable deep subsumption</dd> 
<dt><b><b>-XDefaultSignatures</b></b></dt> 
<dd>Enable default signatures.</dd> 
<dt><b><b>-XDeriveAnyClass</b></b></dt> 
<dd>Enable deriving for any class.</dd> 
<dt><b><b>-XDeriveDataTypeable</b></b></dt> 
<dd>Enable deriving for the <b>Data</b> class.</dd> 
<dt><b><b>-XDeriveFoldable</b></b></dt> 
<dd>Enable deriving for the Foldable class. Implied by <b>DeriveTraversable</b>.</dd> 
<dt><b><b>-XDeriveFunctor</b></b></dt> 
<dd>Enable deriving for the Functor class. Implied by <b>DeriveTraversable</b>.</dd> 
<dt><b><b>-XDeriveGeneric</b></b></dt> 
<dd>Enable deriving for the Generic class.</dd> 
<dt><b><b>-XDeriveLift</b></b></dt> 
<dd>Enable deriving for the Lift class</dd> 
<dt><b><b>-XDeriveTraversable</b></b></dt> 
<dd>Enable deriving for the Traversable class. Implies <b>DeriveFunctor</b> and <b>DeriveFoldable</b>.</dd> 
<dt><b><b>-XDerivingStrategies</b></b></dt> 
<dd>Enables deriving strategies.</dd> 
<dt><b><b>-XDerivingVia</b></b></dt> 
<dd>Enable deriving instances <b>via</b> types of the same runtime representation. Implies <b>DerivingStrategies</b>.</dd> 
<dt><b><b>-XDisambiguateRecordFields</b></b></dt> 
<dd>Enable record field disambiguation. Implied by <b>RecordWildCards</b>.</dd> 
<dt><b><b>-XDuplicateRecordFields</b></b></dt> 
<dd>Allow definition of record types with identically-named fields.</dd> 
<dt><b><b>-XEmptyCase</b></b></dt> 
<dd>Allow empty case alternatives.</dd> 
<dt><b><b>-XEmptyDataDecls</b></b></dt> 
<dd>Allow definition of empty <b>data</b> types.</dd> 
<dt><b><b>-XEmptyDataDeriving</b></b></dt> 
<dd>Allow deriving instances of standard type classes for empty data types.</dd> 
<dt><b><b>-XExistentialQuantification</b></b></dt> 
<dd>Enable liberalised type synonyms.</dd> 
<dt><b><b>-XExplicitForAll</b></b></dt> 
<dd>Enable explicit universal quantification. Implied by <b>ScopedTypeVariables</b>, <b>LiberalTypeSynonyms</b>, <b>RankNTypes</b> and <b>ExistentialQuantification</b>.</dd> 
<dt><b><b>-XExplicitNamespaces</b></b></dt> 
<dd>Enable using the keyword <b>type</b> to specify the namespace of entries in imports and exports (Explicit namespaces in import/export). Implied by <b>TypeOperators</b> and <b>TypeFamilies</b>.</dd> 
<dt><b><b>-XExtendedDefaultRules</b></b></dt> 
<dd>Use GHCi's extended default rules in a normal module.</dd> 
<dt><b><b>-XExtendedLiterals</b></b></dt> 
<dd>Enable numeric literal postfix syntax for unboxed integers.</dd> 
<dt><b><b>-XFieldSelectors</b></b></dt> 
<dd>Control visibility of field selector functions.</dd> 
<dt><b><b>-XFlexibleContexts</b></b></dt> 
<dd>Remove some restrictions on class contexts</dd> 
<dt><b><b>-XFlexibleInstances</b></b></dt> 
<dd>Enable flexible instances. Implies <b>TypeSynonymInstances</b>.</dd> 
<dt><b><b>-XForeignFunctionInterface</b></b></dt> 
<dd>Enable foreign function interface.</dd> 
<dt><b><b>-XFunctionalDependencies</b></b></dt> 
<dd>Enable functional dependencies. Implies <b>MultiParamTypeClasses</b>.</dd> 
<dt><b><b>-XGADTs</b></b></dt> 
<dd>Enable generalised algebraic data types. Implies <b>GADTSyntax</b> and <b>MonoLocalBinds</b>.</dd> 
<dt><b><b>-XGADTSyntax</b></b></dt> 
<dd>Enable generalised algebraic data type syntax.</dd> 
<dt><b><b>-XGeneralisedNewtypeDeriving</b></b></dt> 
<dd>Enable newtype deriving.</dd> 
<dt><b><b>-XGeneralizedNewtypeDeriving</b></b></dt> 
<dd>Enable newtype deriving.</dd> 
<dt><b><b>-XGHC2021</b></b></dt> 
<dd>Use GHC’s set of default language extensions from 2021</dd> 
<dt><b><b>-XGHC2024</b></b></dt> 
<dd>Use GHC’s set of default language extensions from 2024</dd> 
<dt><b><b>-XGHCForeignImportPrim</b></b></dt> 
<dd>Enable prim calling convention. Intended for internal use only.</dd> 
<dt><b><b>-XHaskell2010</b></b></dt> 
<dd>Use the Haskell 2010 language edition.</dd> 
<dt><b><b>-XHaskell98</b></b></dt> 
<dd>Use the Haskell 98 language edition.</dd> 
<dt><b><b>-XHexFloatLiterals</b></b></dt> 
<dd>Enable support for hexadecimal floating point literals.</dd> 
<dt><b><b>-XImplicitParams</b></b></dt> 
<dd>Enable Implicit Parameters.</dd> 
<dt><b><b>-XImportQualifiedPost</b></b></dt> 
<dd><b>ImportQualifiedPost</b> allows the syntax <b>import M qualified</b></dd> 
<dt><b><b>-XImpredicativeTypes</b></b></dt> 
<dd>Enable impredicative types. Implies <b>RankNTypes</b>.</dd> 
<dt><b><b>-XIncoherentInstances</b></b></dt> 
<dd>Enable incoherent instances. Implies <b>OverlappingInstances</b>.</dd> 
<dt><b><b>-XInstanceSigs</b></b></dt> 
<dd>Enable instance signatures.</dd> 
<dt><b><b>-XInterruptibleFFI</b></b></dt> 
<dd>Enable interruptible FFI.</dd> 
<dt><b><b>-XKindSignatures</b></b></dt> 
<dd>Enable kind signatures. Implied by <b>TypeFamilies</b> and <b>PolyKinds</b>.</dd> 
<dt><b><b>-XLambdaCase</b></b></dt> 
<dd>Enable lambda-case expressions.</dd> 
<dt><b><b>-XLexicalNegation</b></b></dt> 
<dd>Use whitespace to determine whether the minus sign stands for negation or subtraction.</dd> 
<dt><b><b>-XLiberalTypeSynonyms</b></b></dt> 
<dd>Enable liberalised type synonyms.</dd> 
<dt><b><b>-XLinearTypes</b></b></dt> 
<dd>Enable linear types. Implies <b>MonoLocalBinds</b>.</dd> 
<dt><b><b>-XListTuplePuns</b></b></dt> 
<dd>Enable punning for list, tuple and sum types.</dd> 
<dt><b><b>-XMagicHash</b></b></dt> 
<dd>Allow <b>#</b> as a postfix modifier on identifiers.</dd> 
<dt><b><b>-XMonadComprehensions</b></b></dt> 
<dd>Enable monad comprehensions.</dd> 
<dt><b><b>-XMonoLocalBinds</b></b></dt> 
<dd>Enable do not generalise local bindings. Implied by <b>TypeFamilies</b> and <b>GADTs</b>.</dd> 
<dt><b><b>-XMultiParamTypeClasses</b></b></dt> 
<dd>Enable multi parameter type classes. Implied by <b>FunctionalDependencies</b>. Implies <b>ConstrainedClassMethods</b>.</dd> 
<dt><b><b>-XMultiWayIf</b></b></dt> 
<dd>Enable multi-way if-expressions.</dd> 
<dt><b><b>-XNamedFieldPuns</b></b></dt> 
<dd>Enable record puns.</dd> 
<dt><b><b>-XNamedWildCards</b></b></dt> 
<dd>Enable named wildcards.</dd> 
<dt><b><b>-XNegativeLiterals</b></b></dt> 
<dd>Enable support for negative literals.</dd> 
<dt><b><b>-XNoImplicitPrelude</b></b></dt> 
<dd>Don't implicitly <b>import Prelude</b>. Implied by <b>RebindableSyntax</b>.</dd> 
<dt><b><b>-XNoMonomorphismRestriction</b></b></dt> 
<dd>Disable the monomorphism restriction.</dd> 
<dt><b><b>-XNondecreasingIndentation</b></b></dt> 
<dd>Allow nested contexts to be at the same indentation level as its enclosing context.</dd> 
<dt><b><b>-XNoPatternGuards</b></b></dt> 
<dd>Disable pattern guards. Implied by <b>Haskell98</b>.</dd> 
<dt><b><b>-XNoTraditionalRecordSyntax</b></b></dt> 
<dd>Disable support for traditional record syntax (as supported by Haskell 98) <b>C {f = x}</b></dd> 
<dt><b><b>-XNPlusKPatterns</b></b></dt> 
<dd>Enable support for <b>n+k</b> patterns. Implied by <b>Haskell98</b>.</dd> 
<dt><b><b>-XNullaryTypeClasses</b></b></dt> 
<dd>Deprecated, does nothing. nullary (no parameter) type classes are now enabled using <b>MultiParamTypeClasses</b>.</dd> 
<dt><b><b>-XNumDecimals</b></b></dt> 
<dd>Enable support for 'fractional' integer literals.</dd> 
<dt><b><b>-XNumericUnderscores</b></b></dt> 
<dd>Enable support for numeric underscores.</dd> 
<dt><b><b>-XOverlappingInstances</b></b></dt> 
<dd>Enable overlapping instances.</dd> 
<dt><b><b>-XOverloadedLabels</b></b></dt> 
<dd>Enable overloaded labels.</dd> 
<dt><b><b>-XOverloadedLists</b></b></dt> 
<dd>Enable overloaded lists.</dd> 
<dt><b><b>-XOverloadedRecordDot</b></b></dt> 
<dd>Record '.' syntax</dd> 
<dt><b><b>-XOverloadedRecordUpdate</b></b></dt> 
<dd>Record '.' syntax record updates</dd> 
<dt><b><b>-XOverloadedStrings</b></b></dt> 
<dd>Enable overloaded string literals.</dd> 
<dt><b><b>-XPackageImports</b></b></dt> 
<dd>Enable package-qualified imports.</dd> 
<dt><b><b>-XParallelListComp</b></b></dt> 
<dd>Enable parallel list comprehensions.</dd> 
<dt><b><b>-XPartialTypeSignatures</b></b></dt> 
<dd>Enable partial type signatures.</dd> 
<dt><b><b>-XPatternSynonyms</b></b></dt> 
<dd>Enable pattern synonyms.</dd> 
<dt><b><b>-XPolyKinds</b></b></dt> 
<dd>Enable kind polymorphism. Implies <b>KindSignatures</b>.</dd> 
<dt><b><b>-XPostfixOperators</b></b></dt> 
<dd>Enable postfix operators.</dd> 
<dt><b><b>-XQualifiedDo</b></b></dt> 
<dd>Enable qualified do-notation desugaring.</dd> 
<dt><b><b>-XQuantifiedConstraints</b></b></dt> 
<dd>Allow <b>forall</b> quantifiers in constraints.</dd> 
<dt><b><b>-XQuasiQuotes</b></b></dt> 
<dd>Enable quasiquotation.</dd> 
<dt><b><b>-XRank2Types</b></b></dt> 
<dd>Enable rank-2 types. Synonym for <b>RankNTypes</b>.</dd> 
<dt><b><b>-XRankNTypes</b></b></dt> 
<dd>Enable rank-N types. Implied by <b>ImpredicativeTypes</b>.</dd> 
<dt><b><b>-XRebindableSyntax</b></b></dt> 
<dd>Employ rebindable syntax. Implies <b>NoImplicitPrelude</b>.</dd> 
<dt><b><b>-XRecordWildCards</b></b></dt> 
<dd>Enable record wildcards. Implies <b>DisambiguateRecordFields</b>.</dd> 
<dt><b><b>-XRecursiveDo</b></b></dt> 
<dd>Enable recursive do (mdo) notation.</dd> 
<dt><b><b>-XRequiredTypeArguments</b></b></dt> 
<dd>Enable required type arguments in terms.</dd> 
<dt><b><b>-XRoleAnnotations</b></b></dt> 
<dd>Enable role annotations.</dd> 
<dt><b><b>-XSafe</b></b></dt> 
<dd>Enable the Safe Haskell Safe mode.</dd> 
<dt><b><b>-XScopedTypeVariables</b></b></dt> 
<dd>Enable lexically-scoped type variables.</dd> 
<dt><b><b>-XStandaloneDeriving</b></b></dt> 
<dd>Enable standalone deriving.</dd> 
<dt><b><b>-XStandaloneKindSignatures</b></b></dt> 
<dd>Allow the use of standalone kind signatures.</dd> 
<dt><b><b>-XStarIsType</b></b></dt> 
<dd>Treat <b>*</b> as <b>Data.Kind.Type</b>.</dd> 
<dt><b><b>-XStaticPointers</b></b></dt> 
<dd>Enable static pointers.</dd> 
<dt><b><b>-XStrict</b></b></dt> 
<dd>Make bindings in the current module strict by default.</dd> 
<dt><b><b>-XStrictData</b></b></dt> 
<dd>Enable default strict datatype fields.</dd> 
<dt><b><b>-XTemplateHaskell</b></b></dt> 
<dd>Enable Template Haskell.</dd> 
<dt><b><b>-XTemplateHaskellQuotes</b></b></dt> 
<dd>Enable quotation subset of Template Haskell.</dd> 
<dt><b><b>-XTransformListComp</b></b></dt> 
<dd>Enable generalised list comprehensions.</dd> 
<dt><b><b>-XTrustworthy</b></b></dt> 
<dd>Enable the Safe Haskell Trustworthy mode.</dd> 
<dt><b><b>-XTupleSections</b></b></dt> 
<dd>Enable tuple sections.</dd> 
<dt><b><b>-XTypeAbstractions</b></b></dt> 
<dd>Enable type abstraction syntax in patterns and type variable binders.</dd> 
<dt><b><b>-XTypeApplications</b></b></dt> 
<dd>Enable type application syntax in terms and types.</dd> 
<dt><b><b>-XTypeData</b></b></dt> 
<dd>Enable type data declarations.</dd> 
<dt><b><b>-XTypeFamilies</b></b></dt> 
<dd>Enable type families. Implies <b>ExplicitNamespaces</b>, <b>KindSignatures</b>, and <b>MonoLocalBinds</b>.</dd> 
<dt><b><b>-XTypeFamilyDependencies</b></b></dt> 
<dd>Enable injective type families. Implies <b>TypeFamilies</b>.</dd> 
<dt><b><b>-XTypeInType</b></b></dt> 
<dd>Deprecated. Enable kind polymorphism and datatype promotion.</dd> 
<dt><b><b>-XTypeOperators</b></b></dt> 
<dd>Enable type operators. Implies <b>ExplicitNamespaces</b>.</dd> 
<dt><b><b>-XTypeSynonymInstances</b></b></dt> 
<dd>Enable type synonyms in instance heads. Implied by <b>FlexibleInstances</b>.</dd> 
<dt><b><b>-XUnboxedSums</b></b></dt> 
<dd>Enable unboxed sums.</dd> 
<dt><b><b>-XUnboxedTuples</b></b></dt> 
<dd>Enable the use of unboxed tuple syntax.</dd> 
<dt><b><b>-XUndecidableInstances</b></b></dt> 
<dd>Enable undecidable instances.</dd> 
<dt><b><b>-XUndecidableSuperClasses</b></b></dt> 
<dd>Allow all superclass constraints, including those that may result in non-termination of the typechecker.</dd> 
<dt><b><b>-XUnicodeSyntax</b></b></dt> 
<dd>Enable unicode syntax.</dd> 
<dt><b><b>-XUnliftedDatatypes</b></b></dt> 
<dd>Enable unlifted data types.</dd> 
<dt><b><b>-XUnliftedFFITypes</b></b></dt> 
<dd>Enable unlifted FFI types</dd> 
<dt><b><b>-XUnliftedNewtypes</b></b></dt> 
<dd>Enable unlifted newtypes.</dd> 
<dt><b><b>-XUnsafe</b></b></dt> 
<dd>Enable Safe Haskell Unsafe mode.</dd> 
<dt><b><b>-XViewPatterns</b></b></dt> 
<dd>Enable view patterns.</dd>
</dl><h3>Linking options</h3> <dl> 
<dt><b><b>-c</b></b></dt> 
<dd>Stop after generating object (<b>.o</b>) file</dd> 
<dt><b><b>-debug</b></b></dt> 
<dd>Use the debugging runtime</dd> 
<dt><b><b>-dylib-install-name ⟨path⟩</b></b></dt> 
<dd>Set the install name (via <b>-install_name</b> passed to Apple's linker), specifying the full install path of the library file. Any libraries or executables that link with it later will pick up that path as their runtime search location for it. (Darwin/OS X only)</dd> 
<dt><b><b>-dynamic</b></b></dt> 
<dd>Build dynamically-linked object files and executables</dd> 
<dt><b><b>-dynload</b></b></dt> 
<dd>Selects one of a number of modes for finding shared libraries at runtime.</dd> 
<dt><b><b>-eventlog</b></b></dt> 
<dd>Enable runtime event tracing</dd> 
<dt><b><b>-fcompact-unwind</b></b></dt> 
<dd>Instruct the linker to produce a <i>__compact_unwind</i> section.</dd> 
<dt><b><b>-fkeep-cafs</b></b></dt> 
<dd>Do not garbage-collect CAFs (top-level expressions) at runtime</dd> 
<dt><b><b>-flink-rts</b></b></dt> 
<dd>Link the runtime when generating a shared or static library</dd> 
<dt><b><b>-fno-embed-manifest</b></b></dt> 
<dd>Do not embed the manifest in the executable (Windows only)</dd> 
<dt><b><b>-fno-gen-manifest</b></b></dt> 
<dd>Do not generate a manifest file (Windows only)</dd> 
<dt><b><b>-fno-shared-implib</b></b></dt> 
<dd>Don't generate an import library for a DLL (Windows only)</dd> 
<dt><b><b>-framework ⟨name⟩</b></b></dt> 
<dd>On Darwin/OS X/iOS only, link in the framework ⟨name⟩. This option corresponds to the <b>-framework</b> option for Apple's Linker.</dd> 
<dt><b><b>-framework-path ⟨dir⟩</b></b></dt> 
<dd>On Darwin/OS X/iOS only, add ⟨dir⟩ to the list of directories searched for frameworks. This option corresponds to the <b>-F</b> option for Apple's Linker.</dd> 
<dt><b><b>-fsplit-sections</b></b></dt> 
<dd>Split sections for link-time dead-code stripping</dd> 
<dt><b><b>-fuse-rpaths</b></b></dt> 
<dd>Set the rpath based on -L flags</dd> 
<dt><b><b>-fwhole-archive-hs-libs</b></b></dt> 
<dd>When linking a binary executable, this inserts the flag <b>-Wl,--whole-archive</b> before any <b>-l</b> flags for Haskell libraries, and <b>-Wl,--no-whole-archive</b> afterwards</dd> 
<dt><b><b>-L ⟨dir⟩</b></b></dt> 
<dd>Add ⟨dir⟩ to the list of directories searched for libraries</dd> 
<dt><b><b>-l ⟨lib⟩</b></b></dt> 
<dd>Link in library ⟨lib⟩</dd> 
<dt><b><b>-main-is ⟨thing⟩</b></b></dt> 
<dd>Set main module and function</dd> 
<dt><b><b>-no-hs-main</b></b></dt> 
<dd>Don't assume this program contains <b>main</b></dd> 
<dt><b><b>-no-pie</b></b></dt> 
<dd>Don't instruct the linker to produce a position-independent executable.</dd> 
<dt><b><b>-no-rtsopts-suggestions</b></b></dt> 
<dd>Don't print RTS suggestions about linking with <b>-rtsopts[=⟨none|some|all|ignore|ignoreAll⟩]</b>.</dd> 
<dt><b><b>-package ⟨name⟩</b></b></dt> 
<dd>Expose package ⟨pkg⟩</dd> 
<dt><b><b>-pie</b></b></dt> 
<dd>Instruct the linker to produce a position-independent executable.</dd> 
<dt><b><b>-rdynamic</b></b></dt> 
<dd>This instructs the linker to add all symbols, not only used ones, to the dynamic symbol table. Currently Linux and Windows/MinGW32 only. This is equivalent to using <b>-optl -rdynamic</b> on Linux, and <b>-optl -export-all-symbols</b> on Windows.</dd> 
<dt><b><b>-rtsopts[=⟨none|some|all|ignore|ignoreAll⟩]</b></b></dt> 
<dd>Control whether the RTS behaviour can be tweaked via command-line flags and the <b>GHCRTS</b> environment variable. Using <b>none</b> means no RTS flags can be given; <b>some</b> means only a minimum of safe options can be given (the default); <b>all</b> (or no argument at all) means that all RTS flags are permitted; <b>ignore</b> means RTS flags can be given, but are treated as regular arguments and passed to the Haskell program as arguments; <b>ignoreAll</b> is the same as <b>ignore</b>, but <b>GHCRTS</b> is also ignored. <b>-rtsopts</b> does not affect <b>-with-rtsopts</b> behavior; flags passed via <b>-with-rtsopts</b> are used regardless of <b>-rtsopts</b>.</dd> 
<dt><b><b>-shared</b></b></dt> 
<dd>Generate a shared library (as opposed to an executable)</dd> 
<dt><b><b>-single-threaded</b></b></dt> 
<dd>Use the single-threaded runtime</dd> 
<dt><b><b>-static</b></b></dt> 
<dd>Use static Haskell libraries</dd> 
<dt><b><b>-staticlib</b></b></dt> 
<dd>Generate a standalone static library (as opposed to an executable). This is useful when cross compiling. The library together with all its dependencies ends up in in a single static library that can be linked against.</dd> 
<dt><b><b>-threaded</b></b></dt> 
<dd>Use the threaded runtime</dd> 
<dt><b><b>-with-rtsopts=⟨opts⟩</b></b></dt> 
<dd>Set the default RTS options to ⟨opts⟩.</dd>
</dl><h3>Miscellaneous options</h3> <dl> 
<dt><b><b>-ddump-mod-cycles</b></b></dt> 
<dd>Dump module cycles</dd> 
<dt><b><b>-fdefer-out-of-scope-variables</b></b></dt> 
<dd>Convert variable out of scope variables errors into warnings. Implied by <b>-fdefer-type-errors</b>. See also <b>-Wdeferred-out-of-scope-variables</b>.</dd> 
<dt><b><b>-fdefer-type-errors</b></b></dt> 
<dd>Turn type errors into warnings, deferring the error until runtime. Implies <b>-fdefer-typed-holes</b> and <b>-fdefer-out-of-scope-variables</b>. See also <b>-Wdeferred-type-errors</b>.</dd> 
<dt><b><b>-fdefer-typed-holes</b></b></dt> 
<dd>Convert typed hole errors into warnings, deferring the error until runtime. Implied by <b>-fdefer-type-errors</b>. See also <b>-Wtyped-holes</b>.</dd> 
<dt><b><b>-fexternal-interpreter</b></b></dt> 
<dd>Run interpreted code in a separate process</dd> 
<dt><b><b>-ffamily-application-cache</b></b></dt> 
<dd>Use a cache when reducing type family applications</dd> 
<dt><b><b>-fglasgow-exts</b></b></dt> 
<dd>Deprecated. Enable most language extensions; see Controlling editions and extensions for exactly which ones.</dd> 
<dt><b><b>-fno-safe-haskell</b></b></dt> 
<dd>Disable Safe Haskell</dd> 
<dt><b><b>-ghcversion-file ⟨path to ghcversion.h⟩</b></b></dt> 
<dd>(GHC as a C compiler only) Use this <b>ghcversion.h</b> file</dd> 
<dt><b><b>-H ⟨size⟩</b></b></dt> 
<dd>Set the minimum size of the heap to ⟨size⟩</dd> 
<dt><b><b>-hidden-module ⟨module name⟩</b></b></dt> 
<dd>A module which should not be visible outside its unit.</dd> 
<dt><b><b>-j[⟨n⟩]</b></b></dt> 
<dd>When compiling with <b>--make</b>, compile ⟨n⟩ modules in parallel.</dd> 
<dt><b><b>-jsem</b></b></dt> 
<dd>When compiling with <b>--make</b>, coordinate with other processes through the semaphore ⟨sem⟩ to compile modules in parallel.</dd> 
<dt><b><b>-reexported-module ⟨module name⟩</b></b></dt> 
<dd>A module which should be reexported from this unit.</dd> 
<dt><b><b>-this-package-name ⟨unit-id⟩</b></b></dt> 
<dd>The name of the package which this module would be part of when installed.</dd> 
<dt><b><b>-unit @⟨filename⟩</b></b></dt> 
<dd>Specify the options to build a specific unit.</dd> 
<dt><b><b>-working-dir ⟨dir⟩</b></b></dt> 
<dd>Specify the directory a unit is expected to be compiled in.</dd>
</dl><h3>Modes of operation</h3> <dl> 
<dt><b><b>--frontend ⟨module⟩</b></b></dt> 
<dd>run GHC with the given frontend plugin; see Frontend plugins for details.</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>Display help</dd> 
<dt><b><b>--info</b></b></dt> 
<dd>display information about the compiler</dd> 
<dt><b><b>--interactive</b></b></dt> 
<dd>Interactive mode - normally used by just running <b>ghci</b>; see Using GHCi for details.</dd> 
<dt><b><b>--make</b></b></dt> 
<dd>Build a multi-module Haskell program, automatically figuring out dependencies. Likely to be much easier, and faster, than using <b>make</b>; see Using ghc --make for details.</dd> 
<dt><b><b>--numeric-version</b></b></dt> 
<dd>display GHC version (numeric only)</dd> 
<dt><b><b>--print-booter-version</b></b></dt> 
<dd>display bootstrap compiler version</dd> 
<dt><b><b>--print-build-platform</b></b></dt> 
<dd>display platform on which GHC was built</dd> 
<dt><b><b>--print-c-compiler-flags</b></b></dt> 
<dd>C compiler flags used to build GHC</dd> 
<dt><b><b>--print-c-compiler-link-flags</b></b></dt> 
<dd>C linker flags used to build GHC</dd> 
<dt><b><b>--print-debug-on</b></b></dt> 
<dd>print whether GHC was built with <b>-DDEBUG</b></dd> 
<dt><b><b>--print-global-package-db</b></b></dt> 
<dd>display GHC's global package database directory</dd> 
<dt><b><b>--print-have-interpreter</b></b></dt> 
<dd>display whether GHC was built with interactive support</dd> 
<dt><b><b>--print-have-native-code-generator</b></b></dt> 
<dd>display whether target platform has NCG support</dd> 
<dt><b><b>--print-host-platform</b></b></dt> 
<dd>display host platform of GHC</dd> 
<dt><b><b>--print-ld-flags</b></b></dt> 
<dd>display linker flags used to compile GHC</dd> 
<dt><b><b>--print-leading-underscore</b></b></dt> 
<dd>display use of leading underscores on symbol names</dd> 
<dt><b><b>--print-libdir</b></b></dt> 
<dd>display GHC library directory</dd> 
<dt><b><b>--print-object-splitting-supported</b></b></dt> 
<dd>display whether GHC supports object splitting</dd> 
<dt><b><b>--print-project-git-commit-id</b></b></dt> 
<dd>display Git commit id GHC is built from</dd> 
<dt><b><b>--print-project-version</b></b></dt> 
<dd>display GHC version</dd> 
<dt><b><b>--print-rts-ways</b></b></dt> 
<dd>display which way RTS was built</dd> 
<dt><b><b>--print-stage</b></b></dt> 
<dd>display <b>stage</b> number of GHC</dd> 
<dt><b><b>--print-support-smp</b></b></dt> 
<dd>display whether GHC was compiled with SMP support</dd> 
<dt><b><b>--print-tables-next-to-code</b></b></dt> 
<dd>display whether GHC was compiled with <b>--enable-tables-next-to-code</b></dd> 
<dt><b><b>--print-target-platform</b></b></dt> 
<dd>display target platform of GHC</dd> 
<dt><b><b>--print-unregisterised</b></b></dt> 
<dd>display whether this GHC was built in unregisterised mode</dd> 
<dt><b><b>--run ⟨file⟩</b></b></dt> 
<dd>Run a Haskell program.</dd> 
<dt><b><b>--show-iface ⟨file⟩</b></b></dt> 
<dd>display the contents of an interface file.</dd> 
<dt><b><b>--show-options</b></b></dt> 
<dd>display the supported command line options</dd> 
<dt><b><b>--supported-extensions</b></b></dt> 
<dd>display the supported language extensions</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>display GHC version</dd> 
<dt><b><b>-e ⟨expr⟩</b></b></dt> 
<dd>Evaluate <b>expr</b>; see Expression evaluation mode for details.</dd> 
<dt><b><b>-M</b></b></dt> 
<dd>generate dependency information suitable for use in a <b>Makefile</b>; see Dependency generation for details.</dd> 
<dt><b><b>-shared</b></b></dt> 
<dd>Create a shared object.</dd>
</dl><h3>Individual optimizations</h3> <dl> 
<dt><b><b>-fasm-shortcutting</b></b></dt> 
<dd>Enable shortcutting on assembly. Implied by <b>-O2</b>.</dd> 
<dt><b><b>-fbinary-blob-threshold=⟨n⟩</b></b></dt> 
<dd><i>default: 500K.</i> Tweak assembly generator for binary blobs.</dd> 
<dt><b><b>-fblock-layout-cfg</b></b></dt> 
<dd>Use the new cfg based block layout algorithm. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fblock-layout-weightless</b></b></dt> 
<dd>Ignore cfg weights for code layout.</dd> 
<dt><b><b>-fblock-layout-weights</b></b></dt> 
<dd>Sets edge weights used by the new code layout algorithm.</dd> 
<dt><b><b>-fcall-arity</b></b></dt> 
<dd>Enable call-arity optimisation. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcase-folding</b></b></dt> 
<dd>Enable constant folding in case expressions. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcase-merge</b></b></dt> 
<dd>Enable case-merging. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcmm-control-flow</b></b></dt> 
<dd>Enable control flow optimisation in the Cmm backend. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcmm-elim-common-blocks</b></b></dt> 
<dd>Enable Cmm common block elimination. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcmm-sink</b></b></dt> 
<dd>Enable Cmm sinking. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcmm-static-pred</b></b></dt> 
<dd>Enable static control flow prediction. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcore-constant-folding</b></b></dt> 
<dd>Enable constant folding in Core. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcpr-anal</b></b></dt> 
<dd>Turn on Constructed Product Result analysis. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcross-module-specialise</b></b></dt> 
<dd>Turn on specialisation of overloaded functions imported from other modules. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fcse</b></b></dt> 
<dd>Enable common sub-expression elimination. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fdicts-cheap</b></b></dt> 
<dd>Make dictionary-valued expressions seem cheap to the optimiser.</dd> 
<dt><b><b>-fdicts-strict</b></b></dt> 
<dd>Make dictionaries strict. Implied by <b>-O2</b>.</dd> 
<dt><b><b>-fdmd-tx-dict-sel</b></b></dt> 
<dd><i>(deprecated)</i> Use a special demand transformer for dictionary selectors.</dd> 
<dt><b><b>-fdmd-unbox-width=⟨n⟩</b></b></dt> 
<dd><i>default: 3.</i> Boxity analysis pretends that returned records with this many fields can be unboxed.</dd> 
<dt><b><b>-fdo-clever-arg-eta-expansion</b></b></dt> 
<dd>Enable sophisticated argument eta-expansion. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fdo-eta-reduction</b></b></dt> 
<dd>Enable eta-reduction. Always enabled by default.</dd> 
<dt><b><b>-fdo-lambda-eta-expansion</b></b></dt> 
<dd>Enable lambda eta-expansion. Always enabled by default.</dd> 
<dt><b><b>-feager-blackholing</b></b></dt> 
<dd>Turn on eager blackholing</dd> 
<dt><b><b>-fenable-rewrite-rules</b></b></dt> 
<dd>Switch on all rewrite rules (including rules generated by automatic specialisation of overloaded functions). Implied by <b>-O</b>.</dd> 
<dt><b><b>-fexcess-precision</b></b></dt> 
<dd>Enable excess intermediate precision</dd> 
<dt><b><b>-fexitification</b></b></dt> 
<dd>Enables exitification optimisation. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fexpose-all-unfoldings</b></b></dt> 
<dd>Expose all unfoldings, even for very large or recursive functions.</dd> 
<dt><b><b>-ffloat-in</b></b></dt> 
<dd>Turn on the float-in transformation. Implied by <b>-O</b>.</dd> 
<dt><b><b>-ffull-laziness</b></b></dt> 
<dd>Turn on full laziness (floating bindings outwards). Implied by <b>-O</b>.</dd> 
<dt><b><b>-ffun-to-thunk</b></b></dt> 
<dd><i>(deprecated)</i> superseded by -ffull-laziness.</dd> 
<dt><b><b>-fignore-asserts</b></b></dt> 
<dd>Ignore assertions in the source. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fignore-interface-pragmas</b></b></dt> 
<dd>Ignore pragmas in interface files. Implied by <b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt; only.</dd> 
<dt><b><b>-finline-generics</b></b></dt> 
<dd>Annotate methods of derived Generic and Generic1 instances with INLINE[1] pragmas based on heuristics. Implied by <b>-O</b>.</dd> 
<dt><b><b>-finline-generics-aggressively</b></b></dt> 
<dd>Annotate methods of all derived Generic and Generic1 instances with INLINE[1] pragmas.</dd> 
<dt><b><b>-finter-module-far-jumps</b></b></dt> 
<dd>Assume code sections can be very large.</dd> 
<dt><b><b>-fkeep-auto-rules</b></b></dt> 
<dd>Keep all &quot;auto&quot; rules, generated by specialisation</dd> 
<dt><b><b>-flate-dmd-anal</b></b></dt> 
<dd>Run demand analysis again, at the end of the simplification pipeline</dd> 
<dt><b><b>-flate-specialise</b></b></dt> 
<dd>Run a late specialisation pass</dd> 
<dt><b><b>-fliberate-case</b></b></dt> 
<dd>Turn on the liberate-case transformation. Implied by <b>-O2</b>.</dd> 
<dt><b><b>-fliberate-case-threshold=⟨n⟩</b></b></dt> 
<dd><i>default: 2000.</i> Set the size threshold for the liberate-case transformation to ⟨n⟩</dd> 
<dt><b><b>-fllvm-pass-vectors-in-regs</b></b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-flocal-float-out</b></b></dt> 
<dd>Enable local floating definitions out of let-binds.</dd> 
<dt><b><b>-flocal-float-out-top-level</b></b></dt> 
<dd>Enable local floating to float top-level bindings</dd> 
<dt><b><b>-floopification</b></b></dt> 
<dd>Turn saturated self-recursive tail-calls into local jumps in the generated assembly. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fmax-forced-spec-args=⟨n⟩</b></b></dt> 
<dd><i>default: 333.</i> Maximum number of value arguments for forced SpecConstr specializations.</dd> 
<dt><b><b>-fmax-inline-alloc-size=⟨n⟩</b></b></dt> 
<dd><i>default: 128.</i> Set the maximum size of inline array allocations to ⟨n⟩ bytes (default: 128).</dd> 
<dt><b><b>-fmax-inline-memcpy-insns=⟨n⟩</b></b></dt> 
<dd><i>default: 32.</i> Inline <b>memcpy</b> calls if they would generate no more than ⟨n⟩ pseudo instructions.</dd> 
<dt><b><b>-fmax-inline-memset-insns=⟨n⟩</b></b></dt> 
<dd><i>default: 32.</i> Inline <b>memset</b> calls if they would generate no more than ⟨n⟩ pseudo instructions</dd> 
<dt><b><b>-fmax-simplifier-iterations=⟨n⟩</b></b></dt> 
<dd><i>default: 4.</i> Set the max iterations for the simplifier.</dd> 
<dt><b><b>-fmax-uncovered-patterns=⟨n⟩</b></b></dt> 
<dd><i>default: 4.</i> Set the maximum number of patterns to display in warnings about non-exhaustive ones.</dd> 
<dt><b><b>-fmax-worker-args=⟨n⟩</b></b></dt> 
<dd><i>default: 10.</i> Maximum number of value arguments for a worker.</dd> 
<dt><b><b>-fno-opt-coercion</b></b></dt> 
<dd>Turn off the coercion optimiser</dd> 
<dt><b><b>-fno-pre-inlining</b></b></dt> 
<dd>Turn off pre-inlining</dd> 
<dt><b><b>-fno-state-hack</b></b></dt> 
<dd>Turn off the state hackwhereby any lambda with a real-world state token as argument is considered to be single-entry. Hence OK to inline things inside it.</dd> 
<dt><b><b>-fomit-interface-pragmas</b></b></dt> 
<dd>Don't generate interface pragmas. Implied by <b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt; only.</dd> 
<dt><b><b>-fomit-yields</b></b></dt> 
<dd>Omit heap checks when no allocation is being performed.</dd> 
<dt><b><b>-foptimal-applicative-do</b></b></dt> 
<dd>Use a slower but better algorithm for ApplicativeDo</dd> 
<dt><b><b>-fpedantic-bottoms</b></b></dt> 
<dd>Make GHC be more precise about its treatment of bottom (but see also <b>-fno-state-hack</b>). In particular, GHC will not eta-expand through a case expression.</dd> 
<dt><b><b>-fpolymorphic-specialisation</b></b></dt> 
<dd>Allow specialisation to abstract over free type variables</dd> 
<dt><b><b>-fregs-graph</b></b></dt> 
<dd>Use the graph colouring register allocator for register allocation in the native code generator.</dd> 
<dt><b><b>-fregs-iterative</b></b></dt> 
<dd>Use the iterative coalescing graph colouring register allocator in the native code generator.</dd> 
<dt><b><b>-fsimpl-tick-factor=⟨n⟩</b></b></dt> 
<dd><i>default: 100.</i> Set the percentage factor for simplifier ticks.</dd> 
<dt><b><b>-fsimplifier-phases=⟨n⟩</b></b></dt> 
<dd><i>default: 2.</i> Set the number of phases for the simplifier. Ignored with <b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt;.</dd> 
<dt><b><b>-fsolve-constant-dicts</b></b></dt> 
<dd>When solving constraints, try to eagerly solve super classes using available dictionaries. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fspec-constr</b></b></dt> 
<dd>Turn on the SpecConstr transformation. Implied by <b>-O2</b>.</dd> 
<dt><b><b>-fspec-constr-count=⟨n⟩</b></b></dt> 
<dd>default: 3.* Set to ⟨n⟩ the maximum number of specialisations that will be created for any one function by the SpecConstr transformation.</dd> 
<dt><b><b>-fspec-constr-keen</b></b></dt> 
<dd>Specialize a call with an explicit constructor argument, even if the argument is not scrutinised in the body of the function</dd> 
<dt><b><b>-fspec-constr-threshold=⟨n⟩</b></b></dt> 
<dd><i>default: 2000.</i> Set the size threshold for the SpecConstr transformation to ⟨n⟩.</dd> 
<dt><b><b>-fspec-eval</b></b></dt> 
<dd>Enables speculative evaluation.</dd> 
<dt><b><b>-fspec-eval-dictfun</b></b></dt> 
<dd>Enables speculative evaluation of dictionary functions.</dd> 
<dt><b><b>-fspecialise</b></b></dt> 
<dd>Turn on specialisation of overloaded functions. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fspecialise-aggressively</b></b></dt> 
<dd>Turn on specialisation of overloaded functions regardless of size, if unfolding is available</dd> 
<dt><b><b>-fspecialise-incoherents</b></b></dt> 
<dd>Enable specialisation on incoherent instances</dd> 
<dt><b><b>-fstatic-argument-transformation</b></b></dt> 
<dd>Turn on the static argument transformation.</dd> 
<dt><b><b>-fstg-cse</b></b></dt> 
<dd>Enable common sub-expression elimination on the STG intermediate language. Implied by <b>-O</b>.</dd> 
<dt><b><b>-fstg-lift-lams</b></b></dt> 
<dd>Enable late lambda lifting on the STG intermediate language. Implied by <b>-O2</b>.</dd> 
<dt><b><b>-fstg-lift-lams-known</b></b></dt> 
<dd>Allow turning known into unknown calls while performing late lambda lifting.</dd> 
<dt><b><b>-fstg-lift-lams-non-rec-args</b></b></dt> 
<dd>Create top-level non-recursive functions with at most &lt;n&gt; parameters while performing late lambda lifting.</dd> 
<dt><b><b>-fstg-lift-lams-rec-args</b></b></dt> 
<dd>Create top-level recursive functions with at most &lt;n&gt; parameters while performing late lambda lifting.</dd> 
<dt><b><b>-fstrictness</b></b></dt> 
<dd>Turn on demand analysis. Implied by <b>-O</b>. Implies <b>-fworker-wrapper</b></dd> 
<dt><b><b>-fstrictness-before=⟨n⟩</b></b></dt> 
<dd>Run an additional demand analysis before simplifier phase ⟨n⟩</dd> 
<dt><b><b>-funbox-small-strict-fields</b></b></dt> 
<dd>Flatten strict constructor fields with a pointer-sized representation. Implied by <b>-O</b>.</dd> 
<dt><b><b>-funbox-strict-fields</b></b></dt> 
<dd>Flatten strict constructor fields</dd> 
<dt><b><b>-funfolding-case-scaling=⟨n⟩</b></b></dt> 
<dd><i>default: 30.</i> Apply a penalty of (inlining_cost * <i>1/n</i>) for each level of case nesting.</dd> 
<dt><b><b>-funfolding-case-threshold=⟨n⟩</b></b></dt> 
<dd><i>default: 2.</i> Reduce inlining for cases nested deeper than n.</dd> 
<dt><b><b>-funfolding-creation-threshold=⟨n⟩</b></b></dt> 
<dd><i>default: 750.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-funfolding-dict-discount=⟨n⟩</b></b></dt> 
<dd><i>default: 30.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-funfolding-fun-discount=⟨n⟩</b></b></dt> 
<dd><i>default: 60.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-funfolding-keeness-factor=⟨n⟩</b></b></dt> 
<dd>This has been deprecated in GHC 9.0.1.</dd> 
<dt><b><b>-funfolding-use-threshold=⟨n⟩</b></b></dt> 
<dd><i>default: 80.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-fworker-wrapper</b></b></dt> 
<dd>Enable the worker/wrapper transformation. Implied by <b>-O</b> and by <b>-fstrictness</b>.</dd> 
<dt><b><b>-fworker-wrapper-cbv</b></b></dt> 
<dd>Enable w/w splits for wrappers whos sole purpose is evaluating arguments.</dd>
</dl><h3>Optimization levels</h3> <dl> 
<dt><b><b>-O</b></b></dt> 
<dd>Enable level 1 optimisations</dd> 
<dt><b><b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt;</b></dt> 
<dd>Disable optimisations (default)</dd> 
<dt><b><b>-O2</b></b></dt> 
<dd>Enable level 2 optimisations</dd> 
<dt><b><b>-O⟨n⟩</b></b></dt> 
<dd>Any -On where n &gt; 2 is the same as -O2.</dd>
</dl><h3>Package options</h3> <dl> 
<dt><b><b>-clear-package-db</b></b></dt> 
<dd>Clear the package db stack.</dd> 
<dt><b><b>-distrust ⟨pkg⟩</b></b></dt> 
<dd>Expose package ⟨pkg⟩ and set it to be distrusted. See Safe Haskell.</dd> 
<dt><b><b>-distrust-all-packages</b></b></dt> 
<dd>Distrust all packages by default. See Safe Haskell.</dd> 
<dt><b><b>-fpackage-trust</b></b></dt> 
<dd>Enable Safe Haskell trusted package requirement for trustworthy modules.</dd> 
<dt><b><b>-global-package-db</b></b></dt> 
<dd>Add the global package db to the stack.</dd> 
<dt><b><b>-hide-all-packages</b></b></dt> 
<dd>Hide all packages by default</dd> 
<dt><b><b>-hide-package ⟨pkg⟩</b></b></dt> 
<dd>Hide package ⟨pkg⟩</dd> 
<dt><b><b>-ignore-package ⟨pkg⟩</b></b></dt> 
<dd>Ignore package ⟨pkg⟩</dd> 
<dt><b><b>-no-auto-link-packages</b></b></dt> 
<dd>Don't automatically link in the base and rts packages.</dd> 
<dt><b><b>-no-global-package-db</b></b></dt> 
<dd>Remove the global package db from the stack.</dd> 
<dt><b><b>-no-user-package-db</b></b></dt> 
<dd>Remove the user's package db from the stack.</dd> 
<dt><b><b>-package ⟨pkg⟩</b></b></dt> 
<dd>Expose package ⟨pkg⟩</dd> 
<dt><b><b>-package-db ⟨file⟩</b></b></dt> 
<dd>Add ⟨file⟩ to the package db stack.</dd> 
<dt><b><b>-package-env ⟨file⟩|⟨name⟩</b></b></dt> 
<dd>Use the specified package environment.</dd> 
<dt><b><b>-package-id ⟨unit-id⟩</b></b></dt> 
<dd>Expose package by id ⟨unit-id⟩</dd> 
<dt><b><b>-this-unit-id ⟨unit-id⟩</b></b></dt> 
<dd>Compile to be part of unit (i.e. package) ⟨unit-id⟩</dd> 
<dt><b><b>-trust ⟨pkg⟩</b></b></dt> 
<dd>Expose package ⟨pkg⟩ and set it to be trusted. See Safe Haskell.</dd> 
<dt><b><b>-user-package-db</b></b></dt> 
<dd>Add the user's package db to the stack.</dd>
</dl><h3>Phases of compilation</h3> <dl> 
<dt><b><b>--merge-objs</b></b></dt> 
<dd>Merge a set of objects into a GHCi library.</dd> 
<dt><b><b>-C</b></b></dt> 
<dd>Stop after generating C (<b>.hc</b> file)</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Stop after generating object (<b>.o</b>) file</dd> 
<dt><b><b>-E</b></b></dt> 
<dd>Stop after preprocessing (<b>.hspp</b> file)</dd> 
<dt><b><b>-F</b></b></dt> 
<dd>Enable the use of a pre-processor (set with <b>-pgmF ⟨cmd⟩</b>)</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Stop after generating assembly (<b>.s</b> file)</dd> 
<dt><b><b>-x ⟨suffix⟩</b></b></dt> 
<dd>Override default behaviour for source files</dd>
</dl><h3>Overriding external programs</h3> <dl> 
<dt><b><b>-pgma ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the assembler</dd> 
<dt><b><b>-pgmc ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the C compiler</dd> 
<dt><b><b>-pgmCmmP ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the C-- C pre-processor</dd> 
<dt><b><b>-pgmcxx ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the C++ compiler</dd> 
<dt><b><b>-pgmF ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the pre-processor (with <b>-F</b> only)</dd> 
<dt><b><b>-pgmi ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the external interpreter command.</dd> 
<dt><b><b>-pgminstall_name_tool ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the program to inject <b>runpath</b> into mach-o dylibs on macOS</dd> 
<dt><b><b>-pgmJSP ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the JavaScript C pre-processor (only for javascript-backend)</dd> 
<dt><b><b>-pgmL ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the literate pre-processor</dd> 
<dt><b><b>-pgml ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the linker</dd> 
<dt><b><b>-pgmlas ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the LLVM assembler</dd> 
<dt><b><b>-pgmlc ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the LLVM compiler</dd> 
<dt><b><b>-pgmlm ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the linker when merging object files</dd> 
<dt><b><b>-pgmlo ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the LLVM optimiser</dd> 
<dt><b><b>-pgmotool ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the program to inspect mach-o dylibs on macOS</dd> 
<dt><b><b>-pgmP ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the C pre-processor (with <b>-cpp</b> only)</dd> 
<dt><b><b>-pgms ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the splitter</dd> 
<dt><b><b>-pgmwindres ⟨cmd⟩</b></b></dt> 
<dd>Use ⟨cmd⟩ as the program for embedding manifests on Windows.</dd>
</dl><h3>Phase-specific options</h3> <dl> 
<dt><b><b>-opta ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the assembler</dd> 
<dt><b><b>-optc ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the C compiler</dd> 
<dt><b><b>-optCmmP ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the C-- C pre-processor.</dd> 
<dt><b><b>-optcxx ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the C++ compiler</dd> 
<dt><b><b>-optF ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the custom pre-processor</dd> 
<dt><b><b>-opti ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the interpreter sub-process.</dd> 
<dt><b><b>-optJSP ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to JavaScript C pre-processor (only for javascript-backend)</dd> 
<dt><b><b>-optL ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the literate pre-processor</dd> 
<dt><b><b>-optl ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the linker</dd> 
<dt><b><b>-optlas ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the LLVM assembler</dd> 
<dt><b><b>-optlc ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the LLVM compiler</dd> 
<dt><b><b>-optlm ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the linker when merging object files.</dd> 
<dt><b><b>-optlo ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to the LLVM optimiser</dd> 
<dt><b><b>-optP ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to cpp (with <b>-cpp</b> only)</dd> 
<dt><b><b>-optwindres ⟨option⟩</b></b></dt> 
<dd>pass ⟨option⟩ to <b>windres</b>.</dd> 
<dt><b><b>-pgmc-supports-no-pie</b></b></dt> 
<dd><i>(deprecated)</i> Indicate that the linker supports <b>-no-pie</b></dd> 
<dt><b><b>-pgml-supports-no-pie</b></b></dt> 
<dd>Indicate that the linker supports <b>-no-pie</b></dd>
</dl><h3>Platform-specific options</h3> <dl> 
<dt><b><b>-mavx</b></b></dt> 
<dd>(x86 only) Enable support for AVX SIMD extensions</dd> 
<dt><b><b>-mavx2</b></b></dt> 
<dd>(x86 only) Enable support for AVX2 SIMD extensions</dd> 
<dt><b><b>-mavx512cd</b></b></dt> 
<dd>(x86 only) Enable support for AVX512-CD SIMD extensions</dd> 
<dt><b><b>-mavx512er</b></b></dt> 
<dd>(x86 only) Enable support for AVX512-ER SIMD extensions</dd> 
<dt><b><b>-mavx512f</b></b></dt> 
<dd>(x86 only) Enable support for AVX512-F SIMD extensions</dd> 
<dt><b><b>-mavx512pf</b></b></dt> 
<dd>(x86 only) Enable support for AVX512-PF SIMD extensions</dd> 
<dt><b><b>-mbmi</b></b></dt> 
<dd>(x86 only) Use BMI1 for bit manipulation operations</dd> 
<dt><b><b>-mbmi2</b></b></dt> 
<dd>(x86 only) Use BMI2 for bit manipulation operations</dd> 
<dt><b><b>-mfma</b></b></dt> 
<dd>Use native FMA instructions for fused multiply-add floating-point operations</dd> 
<dt><b><b>-msse</b></b></dt> 
<dd>(x86 only) Use SSE for floating-point operations</dd> 
<dt><b><b>-msse2</b></b></dt> 
<dd>(x86 only) Use SSE2 for floating-point operations</dd> 
<dt><b><b>-msse3</b></b></dt> 
<dd>(x86 only) Use SSE3 for floating-point operations</dd> 
<dt><b><b>-msse4</b></b></dt> 
<dd>(x86 only) Use SSE4 for floating-point operations</dd> 
<dt><b><b>-msse4.2</b></b></dt> 
<dd>(x86 only) Use SSE4.2 for floating-point operations</dd>
</dl><h3>Compiler plugins</h3> <dl> 
<dt><b><b>-fclear-plugins</b></b></dt> 
<dd>Clear the list of active plugins</dd> 
<dt><b><b>-fplugin-library=⟨file-path⟩;⟨unit-id⟩;⟨module⟩;⟨args⟩</b></b></dt> 
<dd>Load a pre-compiled static plugin from an external library</dd> 
<dt><b><b>-fplugin-opt=⟨module⟩:⟨args⟩</b></b></dt> 
<dd>Give arguments to a plugin module; module must be specified with <b>-fplugin=⟨module⟩</b></dd> 
<dt><b><b>-fplugin-trustworthy</b></b></dt> 
<dd>Trust the used plugins and no longer mark the compiled module as unsafe</dd> 
<dt><b><b>-fplugin=⟨module⟩</b></b></dt> 
<dd>Load a plugin exported by a given module</dd> 
<dt><b><b>-hide-all-plugin-packages</b></b></dt> 
<dd>Hide all packages for plugins by default</dd> 
<dt><b><b>-plugin-package ⟨pkg⟩</b></b></dt> 
<dd>Expose ⟨pkg⟩ for plugins</dd> 
<dt><b><b>-plugin-package-id ⟨pkg-id⟩</b></b></dt> 
<dd>Expose ⟨pkg-id⟩ for plugins</dd>
</dl><h3>Profiling</h3> <dl> 
<dt><b><b>-auto</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fprof-auto-exported</b></dd> 
<dt><b><b>-auto-all</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fprof-auto</b></dd> 
<dt><b><b>-caf-all</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fprof-cafs</b></dd> 
<dt><b><b>-fno-prof-count-entries</b></b></dt> 
<dd>Do not collect entry counts</dd> 
<dt><b><b>-fprof-auto</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all bindings not marked INLINE</dd> 
<dt><b><b>-fprof-auto-calls</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all call sites</dd> 
<dt><b><b>-fprof-auto-exported</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all exported bindings not marked <b>INLINE</b></dd> 
<dt><b><b>-fprof-auto-top</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top-level bindings not marked INLINE</dd> 
<dt><b><b>-fprof-cafs</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all CAFs</dd> 
<dt><b><b>-fprof-callers=⟨name⟩</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all call-sites of the named function.</dd> 
<dt><b><b>-fprof-late</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top level bindings <i>after</i> the core pipeline has run.</dd> 
<dt><b><b>-fprof-late-inline</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top level bindings <i>after</i> the optimizer has run and retain them when inlining.</dd> 
<dt><b><b>-fprof-late-overloaded</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top level overloaded bindings <i>after</i> the core pipeline has run.</dd> 
<dt><b><b>-fprof-late-overloaded-calls</b></b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all call sites that include dictionary arguments <i>after</i> the core pipeline has run.</dd> 
<dt><b><b>-fprof-manual</b></b></dt> 
<dd>Process manual <b>SCC</b> annotations.</dd> 
<dt><b><b>-no-auto</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fno-prof-auto</b></dd> 
<dt><b><b>-no-auto-all</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fno-prof-auto</b></dd> 
<dt><b><b>-no-caf-all</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fno-prof-cafs</b></dd> 
<dt><b><b>-prof</b></b></dt> 
<dd>Turn on profiling</dd> 
<dt><b><b>-ticky</b></b></dt> 
<dd>Turn on ticky-ticky profiling</dd> 
<dt><b><b>-ticky-allocd</b></b></dt> 
<dd>Track the number of times each closure type is allocated.</dd> 
<dt><b><b>-ticky-ap-thunk</b></b></dt> 
<dd>Don't use standard AP thunks on order to get more reliable entry counters.</dd> 
<dt><b><b>-ticky-dyn-thunk</b></b></dt> 
<dd>Track allocations of dynamic thunks</dd> 
<dt><b><b>-ticky-LNE</b></b></dt> 
<dd>Treat join point binders similar to thunks/functions.</dd> 
<dt><b><b>-ticky-tag-checks</b></b></dt> 
<dd>Emit dummy ticky counters to record how many tag-inference checks tag inference avoided.</dd>
</dl><h3>Program coverage</h3> <dl> 
<dt><b><b>-fhpc</b></b></dt> 
<dd>Turn on Haskell program coverage instrumentation</dd> 
<dt><b><b>-hpcdir⟨dir⟩</b></b></dt> 
<dd>Set the directory where GHC places <b>.mix</b> files.</dd>
</dl><h3>Recompilation checking</h3> <dl> 
<dt><b><b>-exclude-module=⟨file⟩</b></b></dt> 
<dd>Regard <b>⟨file⟩</b> as &quot;stable&quot;; i.e., exclude it from having dependencies on it.</dd> 
<dt><b><b>-fforce-recomp</b></b></dt> 
<dd>Turn off recompilation checking. This is implied by any <b>-ddump-X</b> option when compiling a single file (i.e. when using <b>-c</b>).</dd> 
<dt><b><b>-fignore-hpc-changes</b></b></dt> 
<dd>Do not recompile modules just to match changes to HPC flags. This is especially useful for avoiding recompilation when using GHCi, and is enabled by default for GHCi.</dd> 
<dt><b><b>-fignore-optim-changes</b></b></dt> 
<dd>Do not recompile modules just to match changes to optimisation flags. This is especially useful for avoiding recompilation when using GHCi, and is enabled by default for GHCi.</dd> 
<dt><b><b>-include-cpp-deps</b></b></dt> 
<dd>Include preprocessor dependencies</dd> 
<dt><b><b>-include-pkg-deps</b></b></dt> 
<dd>Regard modules imported from packages as unstable</dd>
</dl><h3>Redirecting output</h3> <dl> 
<dt><b><b>-dep-makefile ⟨file⟩</b></b></dt> 
<dd>Use ⟨file⟩ as the makefile</dd> 
<dt><b><b>-dep-suffix ⟨suffix⟩</b></b></dt> 
<dd>Make dependencies that declare that files with suffix <b>.⟨suf⟩⟨osuf⟩</b> depend on interface files with suffix <b>.⟨suf⟩hi</b></dd> 
<dt><b><b>-dumpdir ⟨dir⟩</b></b></dt> 
<dd>redirect dump files</dd> 
<dt><b><b>-dynhisuf ⟨suffix⟩</b></b></dt> 
<dd>set the suffix to use for dynamic interface files</dd> 
<dt><b><b>-dyno ⟨file⟩</b></b></dt> 
<dd>set dynamic output filename</dd> 
<dt><b><b>-dynohi ⟨file⟩</b></b></dt> 
<dd>set the filename in which to put the dynamic interface</dd> 
<dt><b><b>-dynosuf ⟨suffix⟩</b></b></dt> 
<dd>set the dynamic output file suffix</dd> 
<dt><b><b>-hcsuf ⟨suffix⟩</b></b></dt> 
<dd>set the suffix to use for intermediate C files</dd> 
<dt><b><b>-hidir ⟨dir⟩</b></b></dt> 
<dd>set directory for interface files</dd> 
<dt><b><b>-hiedir ⟨dir⟩</b></b></dt> 
<dd>set directory for extended interface files</dd> 
<dt><b><b>-hiesuf ⟨suffix⟩</b></b></dt> 
<dd>set the suffix to use for extended interface files</dd> 
<dt><b><b>-hisuf ⟨suffix⟩</b></b></dt> 
<dd>set the suffix to use for interface files</dd> 
<dt><b><b>-o ⟨file⟩</b></b></dt> 
<dd>set output filename</dd> 
<dt><b><b>-odir ⟨dir⟩</b></b></dt> 
<dd>set directory for object files</dd> 
<dt><b><b>-ohi ⟨file⟩</b></b></dt> 
<dd>set the filename in which to put the interface</dd> 
<dt><b><b>-osuf ⟨suffix⟩</b></b></dt> 
<dd>set the output file suffix</dd> 
<dt><b><b>-outputdir ⟨dir⟩</b></b></dt> 
<dd>set output directory</dd> 
<dt><b><b>-stubdir ⟨dir⟩</b></b></dt> 
<dd>redirect FFI stub files</dd>
</dl><h3>Temporary files</h3> <dl> 
<dt><b><b>-tmpdir ⟨dir⟩</b></b></dt> 
<dd>set the directory for temporary files</dd>
</dl><h3>Verbosity options</h3> <dl> 
<dt><b><b>-fabstract-refinement-hole-fits</b></b></dt> 
<dd><i>default: off.</i> Toggles whether refinements where one or more of the holes are abstract are reported.</dd> 
<dt><b><b>-fdefer-diagnostics</b></b></dt> 
<dd>Defer and group diagnostic messages by severity</dd> 
<dt><b><b>-fdiagnostics-as-json</b></b></dt> 
<dd>Output diagnostics in Json format specified by JSON schema</dd> 
<dt><b><b>-fdiagnostics-color=⟨always|auto|never⟩</b></b></dt> 
<dd>Use colors in error messages</dd> 
<dt><b><b>-fdiagnostics-show-caret</b></b></dt> 
<dd>Whether to show snippets of original source code</dd> 
<dt><b><b>-ferror-spans</b></b></dt> 
<dd>Output full span in error messages</dd> 
<dt><b><b>-fhide-source-paths</b></b></dt> 
<dd>hide module source and object paths</dd> 
<dt><b><b>-fkeep-going</b></b></dt> 
<dd>Continue compilation as far as possible on errors</dd> 
<dt><b><b>-fmax-refinement-hole-fits=⟨n⟩</b></b></dt> 
<dd><i>default: 6.</i> Set the maximum number of refinement hole fits for typed holes to display in type error messages.</dd> 
<dt><b><b>-fmax-relevant-binds=⟨n⟩</b></b></dt> 
<dd><i>default: 6.</i> Set the maximum number of bindings to display in type error messages.</dd> 
<dt><b><b>-fmax-valid-hole-fits=⟨n⟩</b></b></dt> 
<dd><i>default: 6.</i> Set the maximum number of valid hole fits for typed holes to display in type error messages.</dd> 
<dt><b><b>-fno-show-valid-hole-fits</b></b></dt> 
<dd>Disables showing a list of valid hole fits for typed holes in type error messages.</dd> 
<dt><b><b>-fno-sort-valid-hole-fits</b></b></dt> 
<dd>Disables the sorting of the list of valid hole fits for typed holes in type error messages.</dd> 
<dt><b><b>-fprint-axiom-incomps</b></b></dt> 
<dd>Display equation incompatibilities in closed type families</dd> 
<dt><b><b>-fprint-equality-relations</b></b></dt> 
<dd>Distinguish between equality relations when printing</dd> 
<dt><b><b>-fprint-error-index-links=⟨always|auto|never⟩</b></b></dt> 
<dd>Whether to emit diagnostic codes as ANSI hyperlinks to the Haskell Error Index.</dd> 
<dt><b><b>-fprint-expanded-synonyms</b></b></dt> 
<dd>In type errors, also print type-synonym-expanded types.</dd> 
<dt><b><b>-fprint-explicit-coercions</b></b></dt> 
<dd>Print coercions in types</dd> 
<dt><b><b>-fprint-explicit-foralls</b></b></dt> 
<dd>Print explicit <b>forall</b> quantification in types. See also <b>ExplicitForAll</b></dd> 
<dt><b><b>-fprint-explicit-kinds</b></b></dt> 
<dd>Print explicit kind foralls and kind arguments in types. See also <b>KindSignatures</b></dd> 
<dt><b><b>-fprint-explicit-runtime-reps</b></b></dt> 
<dd>Print <b>RuntimeRep</b> and <b>Levity</b> variables in types which are runtime-representation polymorphic.</dd> 
<dt><b><b>-fprint-potential-instances</b></b></dt> 
<dd>display all available instances in type error messages</dd> 
<dt><b><b>-fprint-redundant-promotion-ticks</b></b></dt> 
<dd>Print redundant <b>DataKinds</b> promotion ticks</dd> 
<dt><b><b>-fprint-typechecker-elaboration</b></b></dt> 
<dd>Print extra information from typechecker.</dd> 
<dt><b><b>-fprint-unicode-syntax</b></b></dt> 
<dd>Use unicode syntax when printing expressions, types and kinds. See also <b>UnicodeSyntax</b></dd> 
<dt><b><b>-frefinement-level-hole-fits=⟨n⟩</b></b></dt> 
<dd><i>default: off.</i> Sets the level of refinement of the refinement hole fits, where level <b>n</b> means that hole fits of up to <b>n</b> holes will be considered.</dd> 
<dt><b><b>-freverse-errors</b></b></dt> 
<dd>Output errors in reverse order</dd> 
<dt><b><b>-fshow-docs-of-hole-fits</b></b></dt> 
<dd>Toggles whether to show the documentation of the valid hole fits in the output.</dd> 
<dt><b><b>-fshow-error-context</b></b></dt> 
<dd>Whether to show textual information about error context</dd> 
<dt><b><b>-fshow-hole-constraints</b></b></dt> 
<dd>Show constraints when reporting typed holes.</dd> 
<dt><b><b>-fshow-hole-matches-of-hole-fits</b></b></dt> 
<dd>Toggles whether to show the type of the additional holes in refinement hole fits.</dd> 
<dt><b><b>-fshow-provenance-of-hole-fits</b></b></dt> 
<dd>Toggles whether to show the provenance of the valid hole fits in the output.</dd> 
<dt><b><b>-fshow-type-app-of-hole-fits</b></b></dt> 
<dd>Toggles whether to show the type application of the valid hole fits in the output.</dd> 
<dt><b><b>-fshow-type-app-vars-of-hole-fits</b></b></dt> 
<dd>Toggles whether to show what type each quantified variable takes in a valid hole fit.</dd> 
<dt><b><b>-fshow-type-of-hole-fits</b></b></dt> 
<dd>Toggles whether to show the type of the valid hole fits in the output.</dd> 
<dt><b><b>-fsort-by-size-hole-fits</b></b></dt> 
<dd>Sort valid hole fits by size.</dd> 
<dt><b><b>-fsort-by-subsumption-hole-fits</b></b></dt> 
<dd>Sort valid hole fits by subsumption.</dd> 
<dt><b><b>-funclutter-valid-hole-fits</b></b></dt> 
<dd>Unclutter the list of valid hole fits by not showing provenance nor type applications of suggestions.</dd> 
<dt><b><b>-Rghc-timing</b></b></dt> 
<dd>Summarise timing stats for GHC (same as <b>+RTS -tstderr</b>).</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>verbose mode (equivalent to <b>-v3</b>)</dd> 
<dt><b><b>-v⟨n⟩</b></b></dt> 
<dd>set verbosity level</dd>
</dl><h3>Warnings</h3> <dl> 
<dt><b><b>-fenable-th-splice-warnings</b></b></dt> 
<dd>Generate warnings for Template Haskell splices</dd> 
<dt><b><b>-fhelpful-errors</b></b></dt> 
<dd>Make suggestions for mis-spelled names.</dd> 
<dt><b><b>-fmax-pmcheck-models=⟨n⟩</b></b></dt> 
<dd>soft limit on the number of parallel models the pattern match checker should check a pattern match clause against</dd> 
<dt><b><b>-fshow-warning-groups</b></b></dt> 
<dd>show which group an emitted warning belongs to.</dd> 
<dt><b><b>-fvia-C</b></b></dt> 
<dd>use the C code generator</dd> 
<dt><b><b>-W</b></b></dt> 
<dd>enable normal warnings</dd> 
<dt><b><b>-w</b></b></dt> 
<dd>disable all warnings</dd> 
<dt><b><b>-Wall</b></b></dt> 
<dd>enable almost all warnings (details in Warnings and sanity-checking)</dd> 
<dt><b><b>-Wall-missed-specialisations</b></b></dt> 
<dd>warn when specialisation of any overloaded function fails.</dd> 
<dt><b><b>-Wall-missed-specializations</b></b></dt> 
<dd>alias for <b>-Wall-missed-specialisations</b></dd> 
<dt><b><b>-Wambiguous-fields</b></b></dt> 
<dd>warn about ambiguous field selectors or updates</dd> 
<dt><b><b>-Wauto-orphans</b></b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-Wbadly-staged-types</b></b></dt> 
<dd>warn when type binding is used at the wrong TH stage.</dd> 
<dt><b><b>-Wcompat</b></b></dt> 
<dd>enable future compatibility warnings (details in Warnings and sanity-checking)</dd> 
<dt><b><b>-Wcompat-unqualified-imports</b></b></dt> 
<dd>Report unqualified imports of core libraries which are expected to cause compatibility problems in future releases.</dd> 
<dt><b><b>-Wcpp-undef</b></b></dt> 
<dd>warn on uses of the <i>#if</i> directive on undefined identifiers</dd> 
<dt><b><b>-Wdata-kinds-tc</b></b></dt> 
<dd>warn when an illegal use of a type or kind without <b>DataKinds</b> is caught by the typechecker</dd> 
<dt><b><b>-Wdefault</b></b></dt> 
<dd>enable default flags</dd> 
<dt><b><b>-Wdefaulted-exception-context</b></b></dt> 
<dd>warn when an Control.Exception.Context.ExceptionContext &lt;docs/users_guide/../libraries/base-4.20.2.0-inplace/Control-Exception-Context.html#t:ExceptionContext&gt; implicit parameter is defaulted to Control.Exception.Context.emptyExceptionContext &lt;docs/users_guide/../libraries/base-4.20.2.0-inplace/Control-Exception-Context.html#v:emptyExceptionContext&gt;.</dd> 
<dt><b><b>-Wdeferred-out-of-scope-variables</b></b></dt> 
<dd>Report warnings when variable out-of-scope errors are deferred until runtime. See <b>-fdefer-out-of-scope-variables</b>.</dd> 
<dt><b><b>-Wdeferred-type-errors</b></b></dt> 
<dd>Report warnings when deferred type errors are enabled. This option is enabled by default. See <b>-fdefer-type-errors</b>.</dd> 
<dt><b><b>-Wdeprecated-flags</b></b></dt> 
<dd>warn about uses of commandline flags that are deprecated</dd> 
<dt><b><b>-Wdeprecated-type-abstractions</b></b></dt> 
<dd>warn when type abstractions in constructor patterns are used without enabling <b>TypeApplications</b></dd> 
<dt><b><b>-Wdeprecations</b></b></dt> 
<dd>warn about uses of functions &amp; types that have DEPRECATED pragmas, or WARNING pragmas with the <b>deprecated</b> category.</dd> 
<dt><b><b>-Wderiving-defaults</b></b></dt> 
<dd>warn about default deriving when using both <b>DeriveAnyClass</b> and <b>GeneralizedNewtypeDeriving</b></dd> 
<dt><b><b>-Wderiving-typeable</b></b></dt> 
<dd>warn when Typeable is derived</dd> 
<dt><b><b>-Wdodgy-exports</b></b></dt> 
<dd>warn about dodgy exports</dd> 
<dt><b><b>-Wdodgy-foreign-imports</b></b></dt> 
<dd>warn about dodgy foreign imports</dd> 
<dt><b><b>-Wdodgy-imports</b></b></dt> 
<dd>warn about dodgy imports</dd> 
<dt><b><b>-Wduplicate-constraints</b></b></dt> 
<dd>warn when a constraint appears duplicated in a type signature</dd> 
<dt><b><b>-Wduplicate-exports</b></b></dt> 
<dd>warn when an entity is exported multiple times</dd> 
<dt><b><b>-Wempty-enumerations</b></b></dt> 
<dd>warn about enumerations that are empty</dd> 
<dt><b><b>-Werror</b></b></dt> 
<dd>make warnings fatal</dd> 
<dt><b><b>-Weverything</b></b></dt> 
<dd>enable all warnings supported by GHC</dd> 
<dt><b><b>-Wextended-warnings</b></b></dt> 
<dd>warn about uses of functions &amp; types that have WARNING or DEPRECATED pragmas, across all categories</dd> 
<dt><b><b>-Wextra</b></b></dt> 
<dd>alias for <b>-W</b></dd> 
<dt><b><b>-Wforall-identifier</b></b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-Wgadt-mono-local-binds</b></b></dt> 
<dd>warn when pattern matching on a GADT without MonoLocalBinds</dd> 
<dt><b><b>-Whi-shadowing</b></b></dt> 
<dd><i>(deprecated)</i> warn when a <b>.hi</b> file in the current directory shadows a library</dd> 
<dt><b><b>-Widentities</b></b></dt> 
<dd>warn about uses of Prelude numeric conversions that are probably the identity (and hence could be omitted)</dd> 
<dt><b><b>-Wimplicit-kind-vars</b></b></dt> 
<dd><i>(deprecated)</i> warn when kind variables are implicitly quantified over.</dd> 
<dt><b><b>-Wimplicit-lift</b></b></dt> 
<dd>warn about implicit <b>lift</b> in Template Haskell quotes</dd> 
<dt><b><b>-Wimplicit-prelude</b></b></dt> 
<dd>warn when the Prelude is implicitly imported</dd> 
<dt><b><b>-Wimplicit-rhs-quantification</b></b></dt> 
<dd>warn when type variables on the RHS of a type synonym are implicitly quantified</dd> 
<dt><b><b>-Winaccessible-code</b></b></dt> 
<dd>warn about inaccessible code</dd> 
<dt><b><b>-Wincomplete-export-warnings</b></b></dt> 
<dd>warn when some but not all of exports for a name are warned about</dd> 
<dt><b><b>-Wincomplete-patterns</b></b></dt> 
<dd>warn when a pattern match could fail</dd> 
<dt><b><b>-Wincomplete-record-selectors</b></b></dt> 
<dd>warn when a record selector application could fail</dd> 
<dt><b><b>-Wincomplete-record-updates</b></b></dt> 
<dd>warn when a record update could fail</dd> 
<dt><b><b>-Wincomplete-uni-patterns</b></b></dt> 
<dd>warn when a pattern match in a lambda expression, pattern binding or a lazy pattern could fail</dd> 
<dt><b><b>-Winconsistent-flags</b></b></dt> 
<dd>warn when command line options are inconsistent in some way.</dd> 
<dt><b><b>-Winferred-safe-imports</b></b></dt> 
<dd>warn when an explicitly Safe Haskell module imports a Safe-Inferred one</dd> 
<dt><b><b>-Winline-rule-shadowing</b></b></dt> 
<dd>Warn if a rewrite RULE might fail to fire because the function might be inlined before the rule has a chance to fire. See How rules interact with INLINE/NOINLINE pragmas.</dd> 
<dt><b><b>-Winvalid-haddock</b></b></dt> 
<dd>warn when a Haddock comment occurs in an invalid position</dd> 
<dt><b><b>-Wloopy-superclass-solve</b></b></dt> 
<dd><i>(deprecated)</i> warn when creating potentially-loopy superclass constraint evidence</dd> 
<dt><b><b>-Wmisplaced-pragmas</b></b></dt> 
<dd>warn about uses of file header pragmas in the module body</dd> 
<dt><b><b>-Wmissed-extra-shared-lib</b></b></dt> 
<dd>Warn when GHCi can't load a shared lib.</dd> 
<dt><b><b>-Wmissed-specialisations</b></b></dt> 
<dd>warn when specialisation of an imported, overloaded function fails.</dd> 
<dt><b><b>-Wmissed-specializations</b></b></dt> 
<dd>alias for <b>-Wmissed-specialisations</b></dd> 
<dt><b><b>-Wmissing-deriving-strategies</b></b></dt> 
<dd>warn when a deriving clause is missing a deriving strategy</dd> 
<dt><b><b>-Wmissing-export-lists</b></b></dt> 
<dd>warn when a module declaration does not explicitly list all exports</dd> 
<dt><b><b>-Wmissing-exported-pattern-synonym-signatures</b></b></dt> 
<dd>warn about pattern synonyms without signatures, only if they are exported</dd> 
<dt><b><b>-Wmissing-exported-signatures</b></b></dt> 
<dd>warn about top-level functions without signatures, only if they are exported</dd> 
<dt><b><b>-Wmissing-exported-sigs</b></b></dt> 
<dd><i>(deprecated)</i> warn about top-level functions without signatures, only if they are exported. takes precedence over -Wmissing-signatures</dd> 
<dt><b><b>-Wmissing-fields</b></b></dt> 
<dd>warn when fields of a record are uninitialised</dd> 
<dt><b><b>-Wmissing-home-modules</b></b></dt> 
<dd>warn when encountering a home module imported, but not listed on the command line. Useful for cabal to ensure GHC won't pick up modules, not listed neither in <b>exposed-modules</b>, nor in <b>other-modules</b>.</dd> 
<dt><b><b>-Wmissing-import-lists</b></b></dt> 
<dd>warn when an import declaration does not explicitly list all the names brought into scope</dd> 
<dt><b><b>-Wmissing-kind-signatures</b></b></dt> 
<dd>warn when type declarations don't have kind signatures nor CUSKs</dd> 
<dt><b><b>-Wmissing-local-signatures</b></b></dt> 
<dd>warn about polymorphic local bindings without signatures</dd> 
<dt><b><b>-Wmissing-local-sigs</b></b></dt> 
<dd><i>(deprecated)</i> warn about polymorphic local bindings without signatures</dd> 
<dt><b><b>-Wmissing-methods</b></b></dt> 
<dd>warn when class methods are undefined</dd> 
<dt><b><b>-Wmissing-monadfail-instances</b></b></dt> 
<dd><i>(deprecated)</i> Warn when a failable pattern is used in a do-block that does not have a <b>MonadFail</b> instance.</dd> 
<dt><b><b>-Wmissing-pattern-synonym-signatures</b></b></dt> 
<dd>warn when pattern synonyms do not have type signatures</dd> 
<dt><b><b>-Wmissing-poly-kind-signatures</b></b></dt> 
<dd>warn when inferred polykinded type or class declaration don't have kind signatures nor CUSKs</dd> 
<dt><b><b>-Wmissing-role-annotations</b></b></dt> 
<dd>warn when type declarations don't have role annotations</dd> 
<dt><b><b>-Wmissing-safe-haskell-mode</b></b></dt> 
<dd>warn when the Safe Haskell mode is not explicitly specified.</dd> 
<dt><b><b>-Wmissing-signatures</b></b></dt> 
<dd>warn about top-level functions without signatures</dd> 
<dt><b><b>-Wmissing-space-after-bang</b></b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-Wmonomorphism-restriction</b></b></dt> 
<dd>warn when the Monomorphism Restriction is applied</dd> 
<dt><b><b>-Wname-shadowing</b></b></dt> 
<dd>warn when names are shadowed</dd> 
<dt><b><b>-Wnoncanonical-monad-instances</b></b></dt> 
<dd>warn when <b>Applicative</b> or <b>Monad</b> instances have noncanonical definitions of <b>return</b>, <b>pure</b>, <b>(&gt;&gt;)</b>, or <b>(*&gt;)</b>. See flag description in Warnings and sanity-checking for more details.</dd> 
<dt><b><b>-Wnoncanonical-monadfail-instances</b></b></dt> 
<dd><i>(deprecated)</i> warn when <b>Monad</b> or <b>MonadFail</b> instances have noncanonical definitions of <b>fail</b>.</dd> 
<dt><b><b>-Wnoncanonical-monoid-instances</b></b></dt> 
<dd>warn when <b>Semigroup</b> or <b>Monoid</b> instances have noncanonical definitions of <b>(&lt;&gt;)</b> or <b>mappend</b>. See flag description in Warnings and sanity-checking for more details.</dd> 
<dt><b><b>-Wnot</b></b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-w</b></dd> 
<dt><b><b>-Woperator-whitespace</b></b></dt> 
<dd>warn on prefix, suffix, and tight infix uses of infix operators</dd> 
<dt><b><b>-Woperator-whitespace-ext-conflict</b></b></dt> 
<dd>warn on uses of infix operators that would be parsed differently were a particular GHC extension enabled</dd> 
<dt><b><b>-Worphans</b></b></dt> 
<dd>warn when the module contains orphan instance declarations or rewrite rules</dd> 
<dt><b><b>-Woverflowed-literals</b></b></dt> 
<dd>warn about literals that will overflow their type</dd> 
<dt><b><b>-Woverlapping-patterns</b></b></dt> 
<dd>warn about overlapping patterns</dd> 
<dt><b><b>-Wpartial-fields</b></b></dt> 
<dd>warn when defining a partial record field.</dd> 
<dt><b><b>-Wpartial-type-signatures</b></b></dt> 
<dd>warn about holes in partial type signatures when <b>PartialTypeSignatures</b> is enabled. Not applicable when <b>PartialTypeSignatures</b> is not enabled, in which case errors are generated for such holes.</dd> 
<dt><b><b>-Wprepositive-qualified-module</b></b></dt> 
<dd>Report imports with a leading/prepositive &quot;qualified&quot;</dd> 
<dt><b><b>-Wredundant-bang-patterns</b></b></dt> 
<dd>Warn about redundant bang patterns.</dd> 
<dt><b><b>-Wredundant-constraints</b></b></dt> 
<dd>Have the compiler warn about redundant constraints in type signatures.</dd> 
<dt><b><b>-Wredundant-record-wildcards</b></b></dt> 
<dd>Warn about record wildcard matches when the wildcard binds no patterns.</dd> 
<dt><b><b>-Wredundant-strictness-flags</b></b></dt> 
<dd>Warn about redundant strictness flags.</dd> 
<dt><b><b>-Wsafe</b></b></dt> 
<dd>warn if the module being compiled is regarded to be safe.</dd> 
<dt><b><b>-Wsemigroup</b></b></dt> 
<dd><i>(deprecated)</i> Warn when a <b>Monoid</b> is not <b>Semigroup</b>, and on non-<b>Semigroup</b> definitions of <b>(&lt;&gt;)</b></dd> 
<dt><b><b>-Wsimplifiable-class-constraints</b></b></dt> 
<dd>Warn about class constraints in a type signature that can be simplified using a top-level instance declaration.</dd> 
<dt><b><b>-Wstar-binder</b></b></dt> 
<dd>warn about binding the <b>(*)</b> type operator despite <b>StarIsType</b></dd> 
<dt><b><b>-Wstar-is-type</b></b></dt> 
<dd>warn when <b>*</b> is used to mean <b>Data.Kind.Type</b></dd> 
<dt><b><b>-Wtabs</b></b></dt> 
<dd>warn if there are tabs in the source file</dd> 
<dt><b><b>-Wterm-variable-capture</b></b></dt> 
<dd>warn when an implicitly quantified type variable captures a term's name</dd> 
<dt><b><b>-Wtrustworthy-safe</b></b></dt> 
<dd>warn if the module being compiled is marked as <b>Trustworthy</b> but it could instead be marked as <b>Safe</b>, a more informative bound.</dd> 
<dt><b><b>-Wtype-defaults</b></b></dt> 
<dd>warn when defaulting happens</dd> 
<dt><b><b>-Wtype-equality-out-of-scope</b></b></dt> 
<dd>warn when type equality <b>a ~ b</b> is used despite being out of scope</dd> 
<dt><b><b>-Wtype-equality-requires-operators</b></b></dt> 
<dd>warn when type equality <b>a ~ b</b> is used despite being out of scope</dd> 
<dt><b><b>-Wtyped-holes</b></b></dt> 
<dd>Report warnings when typed hole errors are deferred until runtime. See <b>-fdefer-typed-holes</b>.</dd> 
<dt><b><b>-Wunbanged-strict-patterns</b></b></dt> 
<dd>warn on pattern bind of unlifted variable that is neither bare nor banged</dd> 
<dt><b><b>-Wunicode-bidirectional-format-characters</b></b></dt> 
<dd>warn about the usage of unicode bidirectional layout override characters</dd> 
<dt><b><b>-Wunrecognised-pragmas</b></b></dt> 
<dd>warn about uses of pragmas that GHC doesn't recognise</dd> 
<dt><b><b>-Wunrecognised-warning-flags</b></b></dt> 
<dd>throw a warning when an unrecognised <b>-W...</b> flag is encountered on the command line.</dd> 
<dt><b><b>-Wunsafe</b></b></dt> 
<dd>warn if the module being compiled is regarded to be unsafe. See Safe Haskell</dd> 
<dt><b><b>-Wunsupported-calling-conventions</b></b></dt> 
<dd>warn about use of an unsupported calling convention</dd> 
<dt><b><b>-Wunsupported-llvm-version</b></b></dt> 
<dd>Warn when using <b>-fllvm</b> with an unsupported version of LLVM.</dd> 
<dt><b><b>-Wunticked-promoted-constructors</b></b></dt> 
<dd>warn if promoted constructors are not ticked</dd> 
<dt><b><b>-Wunused-binds</b></b></dt> 
<dd>warn about bindings that are unused. Alias for <b>-Wunused-top-binds</b>, <b>-Wunused-local-binds</b> and <b>-Wunused-pattern-binds</b></dd> 
<dt><b><b>-Wunused-do-bind</b></b></dt> 
<dd>warn about do bindings that appear to throw away values of types other than <b>()</b></dd> 
<dt><b><b>-Wunused-foralls</b></b></dt> 
<dd>warn about type variables in user-written <b>forall</b>\s that are unused</dd> 
<dt><b><b>-Wunused-imports</b></b></dt> 
<dd>warn about unnecessary imports</dd> 
<dt><b><b>-Wunused-local-binds</b></b></dt> 
<dd>warn about local bindings that are unused</dd> 
<dt><b><b>-Wunused-matches</b></b></dt> 
<dd>warn about variables in patterns that aren't used</dd> 
<dt><b><b>-Wunused-packages</b></b></dt> 
<dd>warn when package is requested on command line, but not needed.</dd> 
<dt><b><b>-Wunused-pattern-binds</b></b></dt> 
<dd>warn about pattern match bindings that are unused</dd> 
<dt><b><b>-Wunused-record-wildcards</b></b></dt> 
<dd>Warn about record wildcard matches when none of the bound variables are used.</dd> 
<dt><b><b>-Wunused-top-binds</b></b></dt> 
<dd>warn about top-level bindings that are unused</dd> 
<dt><b><b>-Wunused-type-patterns</b></b></dt> 
<dd>warn about unused type variables which arise from patterns in in type family and data family instances</dd> 
<dt><b><b>-Wwarn</b></b></dt> 
<dd>make warnings non-fatal</dd> 
<dt><b><b>-Wwarnings-deprecations</b></b></dt> 
<dd>warn about uses of functions &amp; types that have DEPRECATED pragmas, or WARNING pragmas with the <b>deprecated</b> category. Alias for <b>-Wdeprecations</b>.</dd> 
<dt><b><b>-Wwrong-do-bind</b></b></dt> 
<dd>warn about do bindings that appear to throw away monadic values that you should have bound instead</dd> 
<dt><b><b>-Wx-⟨category⟩</b></b></dt> 
<dd>warn about uses of functions &amp; types that have WARNING pragmas with the given category</dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright 2015. The University Court of the University of Glasgow. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>&lt;https://www.haskell.org/ghc&gt; the GHC homepage</p> <h2>Author</h2>
<p>The GHC Team</p> <h2>Copyright</h2>
<p>2023, GHC Team</p>

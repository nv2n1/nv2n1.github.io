---

title: "ghc(1)"
name: "ghc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghc/"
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
<dt><b><b>-dynamic-too</b> &lt;#ghc-flag-dynamic-too&gt;</b></dt> 
<dd>Build dynamic object files <i>as well as</i> static object files during compilation</dd> 
<dt><b><b>-fasm</b> &lt;#ghc-flag--fllvm&gt;</b></dt> 
<dd>Use the native code generator &lt;#native-code-gen&gt;</dd> 
<dt><b><b>-fbyte-code</b> &lt;#ghc-flag-fbyte-code&gt;</b></dt> 
<dd>Generate byte-code</dd> 
<dt><b><b>-fbyte-code-and-object-code</b> &lt;#ghc-flag-fbyte-code-and-object-code&gt;</b></dt> 
<dd>Generate object code and byte-code</dd> 
<dt><b><b>-fexpose-internal-symbols</b> &lt;#ghc-flag-fexpose-internal-symbols&gt;</b></dt> 
<dd>Produce symbols for all functions, including internal functions.</dd> 
<dt><b><b>-fexternal-dynamic-refs</b> &lt;#ghc-flag-fexternal-dynamic-refs&gt;</b></dt> 
<dd>Generate code for linking against dynamic libraries</dd> 
<dt><b><b>-fllvm</b> &lt;#ghc-flag-fllvm&gt;</b></dt> 
<dd>Compile using the LLVM code generator &lt;#llvm-code-gen&gt;</dd> 
<dt><b><b>-fno-code</b> &lt;#ghc-flag-fno-code&gt;</b></dt> 
<dd>Omit code generation</dd> 
<dt><b><b>-fobject-code</b> &lt;#ghc-flag-fobject-code&gt;</b></dt> 
<dd>Generate object code</dd> 
<dt><b><b>-fPIC</b> &lt;#ghc-flag-fPIC&gt;</b></dt> 
<dd>Generate position-independent code (where available)</dd> 
<dt><b><b>-fPIE</b> &lt;#ghc-flag-fPIE&gt;</b></dt> 
<dd>Generate code for a position-independent executable (where available)</dd> 
<dt><b><b>-fprefer-byte-code</b> &lt;#ghc-flag-fprefer-byte-code&gt;</b></dt> 
<dd>Use byte-code if it is available to evaluate TH splices</dd> 
<dt><b><b>-fwrite-if-simplified-core</b> &lt;#ghc-flag-fwrite-if-simplified-core&gt;</b></dt> 
<dd>Write an interface file containing the simplified core of the module.</dd> 
<dt><b><b>-fwrite-interface</b> &lt;#ghc-flag-fwrite-interface&gt;</b></dt> 
<dd>Always write interface files</dd>
</dl><h3>Debugging the compiler</h3> <dl> 
<dt><b><b>-dasm-lint</b> &lt;#ghc-flag-dasm-lint&gt;</b></dt> 
<dd>ASM pass sanity checking</dd> 
<dt><b><b>-dcmm-lint</b> &lt;#ghc-flag-dcmm-lint&gt;</b></dt> 
<dd>C-\- pass sanity checking</dd> 
<dt><b><b>-dcore-lint</b> &lt;#ghc-flag-dcore-lint&gt;</b></dt> 
<dd>Turn on internal sanity checking</dd> 
<dt><b><b>-ddisable-js-c-sources</b> &lt;#ghc-flag-ddisable-js-c-sources&gt;</b></dt> 
<dd>Disable the link with C sources compiled to JavaScript</dd> 
<dt><b><b>-ddisable-js-minifier</b> &lt;#ghc-flag-ddisable-js-minifier&gt;</b></dt> 
<dd>Generate pretty-printed JavaScript code instead of minified (compacted) code.</dd> 
<dt><b><b>-ddump-asm</b> &lt;#ghc-flag-ddump-asm&gt;</b></dt> 
<dd>Dump final assembly</dd> 
<dt><b><b>-ddump-asm-conflicts</b> &lt;#ghc-flag-ddump-asm-conflicts&gt;</b></dt> 
<dd>Dump register conflicts from the register allocator.</dd> 
<dt><b><b>-ddump-asm-liveness</b> &lt;#ghc-flag-ddump-asm-liveness&gt;</b></dt> 
<dd>Dump assembly augmented with register liveness</dd> 
<dt><b><b>-ddump-asm-native</b> &lt;#ghc-flag-ddump-asm-native&gt;</b></dt> 
<dd>Dump initial assembly</dd> 
<dt><b><b>-ddump-asm-regalloc</b> &lt;#ghc-flag-ddump-asm-regalloc&gt;</b></dt> 
<dd>Dump the result of register allocation</dd> 
<dt><b><b>-ddump-asm-regalloc-stages</b> &lt;#ghc-flag-ddump-asm-regalloc-stages&gt;</b></dt> 
<dd>Dump the build/spill stages of the <b>-fregs-graph</b> &lt;#ghc-flag-fregs-graph&gt; register allocator.</dd> 
<dt><b><b>-ddump-asm-stats</b> &lt;#ghc-flag-ddump-asm-stats&gt;</b></dt> 
<dd>Dump statistics from the register allocator.</dd> 
<dt><b><b>-ddump-bcos</b> &lt;#ghc-flag-ddump-bcos&gt;</b></dt> 
<dd>Dump interpreter byte code</dd> 
<dt><b><b>-ddump-c-backend</b> &lt;#ghc-flag-ddump-c-backend&gt;</b></dt> 
<dd>Dump C code produced by the C (unregisterised) backend.</dd> 
<dt><b><b>-ddump-call-arity</b> &lt;#ghc-flag-ddump-call-arity&gt;</b></dt> 
<dd>Dump output of the call arity analysis pass.</dd> 
<dt><b><b>-ddump-cfg-weights</b> &lt;#ghc-flag-ddump-cfg-weights&gt;</b></dt> 
<dd>Dump the assumed weights of the CFG.</dd> 
<dt><b><b>-ddump-cmm</b> &lt;#ghc-flag-ddump-cmm&gt;</b></dt> 
<dd>Dump the final C-\- output</dd> 
<dt><b><b>-ddump-cmm-caf</b> &lt;#ghc-flag-ddump-cmm-caf&gt;</b></dt> 
<dd>Dump the results of the C-\- CAF analysis pass.</dd> 
<dt><b><b>-ddump-cmm-cbe</b> &lt;#ghc-flag-ddump-cmm-cbe&gt;</b></dt> 
<dd>Dump the results of common block elimination</dd> 
<dt><b><b>-ddump-cmm-cfg</b> &lt;#ghc-flag-ddump-cmm-cfg&gt;</b></dt> 
<dd>Dump the results of the C-\- control flow optimisation pass.</dd> 
<dt><b><b>-ddump-cmm-cps</b> &lt;#ghc-flag-ddump-cmm-cps&gt;</b></dt> 
<dd>Dump the results of the CPS pass</dd> 
<dt><b><b>-ddump-cmm-from-stg</b> &lt;#ghc-flag-ddump-cmm-from-stg&gt;</b></dt> 
<dd>Dump STG-to-C-\- output</dd> 
<dt><b><b>-ddump-cmm-info</b> &lt;#ghc-flag-ddump-cmm-info&gt;</b></dt> 
<dd>Dump the results of the C-\- info table augmentation pass.</dd> 
<dt><b><b>-ddump-cmm-opt</b> &lt;#ghc-flag-ddump-cmm-opt&gt;</b></dt> 
<dd>Dump the results of C-\- to C-\- optimising passes</dd> 
<dt><b><b>-ddump-cmm-proc</b> &lt;#ghc-flag-ddump-cmm-proc&gt;</b></dt> 
<dd>Dump the results of proc-point analysis</dd> 
<dt><b><b>-ddump-cmm-procmap</b> &lt;#ghc-flag-ddump-cmm-procmap&gt;</b></dt> 
<dd>Dump the results of the C-\- proc-point map pass.</dd> 
<dt><b><b>-ddump-cmm-raw</b> &lt;#ghc-flag-ddump-cmm-raw&gt;</b></dt> 
<dd>Dump raw C-\-</dd> 
<dt><b><b>-ddump-cmm-sink</b> &lt;#ghc-flag-ddump-cmm-sink&gt;</b></dt> 
<dd>Dump the results of the C-\- sinking pass.</dd> 
<dt><b><b>-ddump-cmm-sp</b> &lt;#ghc-flag-ddump-cmm-sp&gt;</b></dt> 
<dd>Dump the results of the C-\- stack layout pass.</dd> 
<dt><b><b>-ddump-cmm-split</b> &lt;#ghc-flag-ddump-cmm-split&gt;</b></dt> 
<dd>Dump the results of the C-\- proc-point splitting pass.</dd> 
<dt><b><b>-ddump-cmm-switch</b> &lt;#ghc-flag-ddump-cmm-switch&gt;</b></dt> 
<dd>Dump the results of switch lowering passes</dd> 
<dt><b><b>-ddump-cmm-thread-sanitizer</b> &lt;#ghc-flag-ddump-cmm-thread-sanitizer&gt;</b></dt> 
<dd>Dump the results of the C-\- ThreadSanitizer elaboration pass.</dd> 
<dt><b><b>-ddump-cmm-verbose</b> &lt;#ghc-flag-ddump-cmm-verbose&gt;</b></dt> 
<dd>Write output from main C-\- pipeline passes to files</dd> 
<dt><b><b>-ddump-cmm-verbose-by-proc</b> &lt;#ghc-flag-ddump-cmm-verbose-by-proc&gt;</b></dt> 
<dd>Show output from main C-\- pipeline passes (grouped by proc)</dd> 
<dt><b><b>-ddump-core-stats</b> &lt;#ghc-flag-ddump-core-stats&gt;</b></dt> 
<dd>Print a one-line summary of the size of the Core program at the end of the optimisation pipeline</dd> 
<dt><b><b>-ddump-cpr-signatures</b> &lt;#ghc-flag-ddump-cpr-signatures&gt;</b></dt> 
<dd>Dump CPR signatures</dd> 
<dt><b><b>-ddump-cpranal</b> &lt;#ghc-flag-ddump-cpranal&gt;</b></dt> 
<dd>Dump CPR analysis output</dd> 
<dt><b><b>-ddump-cs-trace</b> &lt;#ghc-flag-ddump-cs-trace&gt;</b></dt> 
<dd>Trace constraint solver</dd> 
<dt><b><b>-ddump-cse</b> &lt;#ghc-flag-ddump-cse&gt;</b></dt> 
<dd>Dump CSE output</dd> 
<dt><b><b>-ddump-debug</b> &lt;#ghc-flag-ddump-debug&gt;</b></dt> 
<dd>Dump generated DWARF debug information</dd> 
<dt><b><b>-ddump-deriv</b> &lt;#ghc-flag-ddump-deriv&gt;</b></dt> 
<dd>Dump deriving output</dd> 
<dt><b><b>-ddump-dmd-signatures</b> &lt;#ghc-flag-ddump-dmd-signatures&gt;</b></dt> 
<dd>Dump top-level demand signatures</dd> 
<dt><b><b>-ddump-dmdanal</b> &lt;#ghc-flag-ddump-dmdanal&gt;</b></dt> 
<dd>Dump demand analysis output</dd> 
<dt><b><b>-ddump-ds</b> &lt;#ghc-flag-ddump-ds&gt;</b></dt> 
<dd>Dump desugarer output.</dd> 
<dt><b><b>-ddump-ec-trace</b> &lt;#ghc-flag-ddump-ec-trace&gt;</b></dt> 
<dd>Trace exhaustiveness checker</dd> 
<dt><b><b>-ddump-exitify</b> &lt;#ghc-flag-ddump-exitify&gt;</b></dt> 
<dd>Dump output of the exitification pass.</dd> 
<dt><b><b>-ddump-faststrings</b> &lt;#ghc-flag-ddump-faststrings&gt;</b></dt> 
<dd>Dump the whole FastString table when finished</dd> 
<dt><b><b>-ddump-file-prefix=⟨str⟩</b> &lt;#ghc-flag-ddump-file-prefix-str&gt;</b></dt> 
<dd>Set the prefix of the filenames used for debugging output.</dd> 
<dt><b><b>-ddump-float-in</b> &lt;#ghc-flag-ddump-float-in&gt;</b></dt> 
<dd>Dump float in output</dd> 
<dt><b><b>-ddump-foreign</b> &lt;#ghc-flag-ddump-foreign&gt;</b></dt> 
<dd>Dump <b>foreign export</b> stubs</dd> 
<dt><b><b>-ddump-full-laziness</b> &lt;#ghc-flag-ddump-full-laziness&gt;</b></dt> 
<dd>Dump full laziness pass output</dd> 
<dt><b><b>-ddump-hie</b> &lt;#ghc-flag-ddump-hie&gt;</b></dt> 
<dd>Dump the hie file syntax tree</dd> 
<dt><b><b>-ddump-hpc</b> &lt;#ghc-flag-ddump-hpc&gt;</b></dt> 
<dd>An alias for <b>-ddump-ticked</b> &lt;#ghc-flag-ddump-ticked&gt;.</dd> 
<dt><b><b>-ddump-if-trace</b> &lt;#ghc-flag-ddump-if-trace&gt;</b></dt> 
<dd>Trace interface files</dd> 
<dt><b><b>-ddump-inlinings</b> &lt;#ghc-flag-ddump-inlinings&gt;</b></dt> 
<dd>Dump inlinings performed by the simplifier.</dd> 
<dt><b><b>-ddump-js</b> &lt;#ghc-flag-ddump-js&gt;</b></dt> 
<dd>Dump final JavaScript code</dd> 
<dt><b><b>-ddump-json</b> &lt;#ghc-flag-ddump-json&gt;</b></dt> 
<dd><i>(deprecated)</i> Use <b>-fdiagnostics-as-json</b> &lt;#ghc-flag-fdiagnostics-as-json&gt; instead</dd> 
<dt><b><b>-ddump-late-cc</b> &lt;#ghc-flag-ddump-late-cc&gt;</b></dt> 
<dd>Dump core with late cost centres added</dd> 
<dt><b><b>-ddump-liberate-case</b> &lt;#ghc-flag-ddump-liberate-case&gt;</b></dt> 
<dd>Dump liberate case output</dd> 
<dt><b><b>-ddump-llvm</b> &lt;#ghc-flag-ddump-llvm&gt;</b></dt> 
<dd>Dump LLVM intermediate code.</dd> 
<dt><b><b>-ddump-mod-map</b> &lt;#ghc-flag-ddump-mod-map&gt;</b></dt> 
<dd>Dump the state of the module mapping database.</dd> 
<dt><b><b>-ddump-occur-anal</b> &lt;#ghc-flag-ddump-occur-anal&gt;</b></dt> 
<dd>Dump occurrence analysis output</dd> 
<dt><b><b>-ddump-opt-cmm</b> &lt;#ghc-flag-ddump-opt-cmm&gt;</b></dt> 
<dd>Dump the results of C-\- to C-\- optimising passes</dd> 
<dt><b><b>-ddump-parsed</b> &lt;#ghc-flag-ddump-parsed&gt;</b></dt> 
<dd>Dump parse tree</dd> 
<dt><b><b>-ddump-parsed-ast</b> &lt;#ghc-flag-ddump-parsed-ast&gt;</b></dt> 
<dd>Dump parser output as a syntax tree</dd> 
<dt><b><b>-ddump-prep</b> &lt;#ghc-flag-ddump-prep&gt;</b></dt> 
<dd>Dump prepared core</dd> 
<dt><b><b>-ddump-rn</b> &lt;#ghc-flag-ddump-rn&gt;</b></dt> 
<dd>Dump renamer output</dd> 
<dt><b><b>-ddump-rn-ast</b> &lt;#ghc-flag-ddump-rn-ast&gt;</b></dt> 
<dd>Dump renamer output as a syntax tree</dd> 
<dt><b><b>-ddump-rn-stats</b> &lt;#ghc-flag-ddump-rn-stats&gt;</b></dt> 
<dd>Renamer stats</dd> 
<dt><b><b>-ddump-rn-trace</b> &lt;#ghc-flag-ddump-rn-trace&gt;</b></dt> 
<dd>Trace renamer</dd> 
<dt><b><b>-ddump-rtti</b> &lt;#ghc-flag-ddump-rtti&gt;</b></dt> 
<dd>Trace runtime type inference</dd> 
<dt><b><b>-ddump-rule-firings</b> &lt;#ghc-flag-ddump-rule-firings&gt;</b></dt> 
<dd>Dump rule firing info</dd> 
<dt><b><b>-ddump-rule-rewrites</b> &lt;#ghc-flag-ddump-rule-rewrites&gt;</b></dt> 
<dd>Dump detailed rule firing info</dd> 
<dt><b><b>-ddump-rules</b> &lt;#ghc-flag-ddump-rules&gt;</b></dt> 
<dd>Dump rewrite rules</dd> 
<dt><b><b>-ddump-simpl</b> &lt;#ghc-flag-ddump-simpl&gt;</b></dt> 
<dd>Dump final simplifier output</dd> 
<dt><b><b>-ddump-simpl-iterations</b> &lt;#ghc-flag-ddump-simpl-iterations&gt;</b></dt> 
<dd>Dump output from each simplifier iteration</dd> 
<dt><b><b>-ddump-simpl-stats</b> &lt;#ghc-flag-ddump-simpl-stats&gt;</b></dt> 
<dd>Dump simplifier stats</dd> 
<dt><b><b>-ddump-simpl-trace</b> &lt;#ghc-flag-ddump-simpl-trace&gt;</b></dt> 
<dd>Dump trace messages in simplifier</dd> 
<dt><b><b>-ddump-spec</b> &lt;#ghc-flag-ddump-spec&gt;</b></dt> 
<dd>Dump specialiser output</dd> 
<dt><b><b>-ddump-spec-constr</b> &lt;#ghc-flag-ddump-spec-constr&gt;</b></dt> 
<dd>Dump specialiser output from SpecConstr</dd> 
<dt><b><b>-ddump-splices</b> &lt;#ghc-flag-ddump-splices&gt;</b></dt> 
<dd>Dump TH spliced expressions, and what they evaluate to</dd> 
<dt><b><b>-ddump-static-argument-transformation</b> &lt;#ghc-flag-ddump-static-argument-transformation&gt;</b></dt> 
<dd>Dump static argument transformation output</dd> 
<dt><b><b>-ddump-stg</b> &lt;#ghc-flag-ddump-stg&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-ddump-stg-from-core</b> &lt;#ghc-flag-ddump-stg-from-core&gt;</dd> 
<dt><b><b>-ddump-stg-cg</b> &lt;#ghc-flag-ddump-stg-cg&gt;</b></dt> 
<dd>Show output after Stg2Stg</dd> 
<dt><b><b>-ddump-stg-final</b> &lt;#ghc-flag-ddump-stg-final&gt;</b></dt> 
<dd>Show output of last STG pass.</dd> 
<dt><b><b>-ddump-stg-from-core</b> &lt;#ghc-flag-ddump-stg-from-core&gt;</b></dt> 
<dd>Show CoreToStg output</dd> 
<dt><b><b>-ddump-stg-tags</b> &lt;#ghc-flag-ddump-stg-tags&gt;</b></dt> 
<dd>Show output of the tag inference pass.</dd> 
<dt><b><b>-ddump-stg-unarised</b> &lt;#ghc-flag-ddump-stg-unarised&gt;</b></dt> 
<dd>Show unarised STG</dd> 
<dt><b><b>-ddump-str-signatures</b> &lt;#ghc-flag-ddump-str-signatures&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-ddump-dmd-signatures</b> &lt;#ghc-flag-ddump-dmd-signatures&gt;</dd> 
<dt><b><b>-ddump-stranal</b> &lt;#ghc-flag-ddump-stranal&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-ddump-dmdanal</b> &lt;#ghc-flag-ddump-dmdanal&gt;</dd> 
<dt><b><b>-ddump-tc</b> &lt;#ghc-flag-ddump-tc&gt;</b></dt> 
<dd>Dump typechecker output</dd> 
<dt><b><b>-ddump-tc-ast</b> &lt;#ghc-flag-ddump-tc-ast&gt;</b></dt> 
<dd>Dump typechecker output as a syntax tree</dd> 
<dt><b><b>-ddump-tc-trace</b> &lt;#ghc-flag-ddump-tc-trace&gt;</b></dt> 
<dd>Trace typechecker</dd> 
<dt><b><b>-ddump-ticked</b> &lt;#ghc-flag-ddump-ticked&gt;</b></dt> 
<dd>Dump the code instrumented by HPC (Observing Code Coverage &lt;#hpc&gt;).</dd> 
<dt><b><b>-ddump-timings</b> &lt;#ghc-flag-ddump-timings&gt;</b></dt> 
<dd>Dump per-pass timing and allocation statistics</dd> 
<dt><b><b>-ddump-to-file</b> &lt;#ghc-flag-ddump-to-file&gt;</b></dt> 
<dd>Dump to files instead of stdout</dd> 
<dt><b><b>-ddump-types</b> &lt;#ghc-flag-ddump-types&gt;</b></dt> 
<dd>Dump type signatures</dd> 
<dt><b><b>-ddump-verbose-inlinings</b> &lt;#ghc-flag-ddump-verbose-inlinings&gt;</b></dt> 
<dd>Dump all considered inlinings</dd> 
<dt><b><b>-ddump-view-pattern-commoning</b> &lt;#ghc-flag-ddump-view-pattern-commoning&gt;</b></dt> 
<dd>Dump commoned view patterns</dd> 
<dt><b><b>-ddump-worker-wrapper</b> &lt;#ghc-flag-ddump-worker-wrapper&gt;</b></dt> 
<dd>Dump worker-wrapper output</dd> 
<dt><b><b>-dfaststring-stats</b> &lt;#ghc-flag-dfaststring-stats&gt;</b></dt> 
<dd>Show statistics for fast string usage when finished</dd> 
<dt><b><b>-dhex-word-literals</b> &lt;#ghc-flag-dhex-word-literals&gt;</b></dt> 
<dd>Print values of type <i>Word#</i> in hexadecimal.</dd> 
<dt><b><b>-dinitial-unique=⟨s⟩</b> &lt;#ghc-flag-dinitial-unique-s&gt;</b></dt> 
<dd>Start <b>UniqSupply</b> allocation from ⟨s⟩.</dd> 
<dt><b><b>-dinline-check=⟨str⟩</b> &lt;#ghc-flag-dinline-check-str&gt;</b></dt> 
<dd>Dump information about inlining decisions</dd> 
<dt><b><b>-dipe-stats</b> &lt;#ghc-flag-dipe-stats&gt;</b></dt> 
<dd>Show statistics about IPE information</dd> 
<dt><b><b>-dkeep-comments</b> &lt;#ghc-flag-dkeep-comments&gt;</b></dt> 
<dd>Include comments in the parser. Useful in combination with <b>-ddump-parsed-ast</b> &lt;#ghc-flag-ddump-parsed-ast&gt;.</dd> 
<dt><b><b>-dlinear-core-lint</b> &lt;#ghc-flag-dlinear-core-lint&gt;</b></dt> 
<dd>Turn on internal sanity checking</dd> 
<dt><b><b>-dlint</b> &lt;#ghc-flag-dlint&gt;</b></dt> 
<dd>Enable several common internal sanity checkers</dd> 
<dt><b><b>-dno-debug-output</b> &lt;#ghc-flag-dno-debug-output&gt;</b></dt> 
<dd>Suppress unsolicited debugging output</dd> 
<dt><b><b>-dno-typeable-binds</b> &lt;#ghc-flag-dno-typeable-binds&gt;</b></dt> 
<dd>Don't generate bindings for Typeable methods</dd> 
<dt><b><b>-dppr-case-as-let</b> &lt;#ghc-flag-dppr-case-as-let&gt;</b></dt> 
<dd>Print single alternative case expressions as strict lets.</dd> 
<dt><b><b>-dppr-cols=⟨n⟩</b> &lt;#ghc-flag-dppr-cols-n&gt;</b></dt> 
<dd>Set the width of debugging output. For example <b>-dppr-cols200</b></dd> 
<dt><b><b>-dppr-debug</b> &lt;#ghc-flag-dppr-debug&gt;</b></dt> 
<dd>Turn on debug printing (more verbose)</dd> 
<dt><b><b>-dppr-user-length</b> &lt;#ghc-flag-dppr-user-length&gt;</b></dt> 
<dd>Set the depth for printing expressions in error msgs</dd> 
<dt><b><b>-drule-check=⟨str⟩</b> &lt;#ghc-flag-drule-check-str&gt;</b></dt> 
<dd>Dump information about potential rule application</dd> 
<dt><b><b>-dshow-passes</b> &lt;#ghc-flag-dshow-passes&gt;</b></dt> 
<dd>Print out each pass name as it happens</dd> 
<dt><b><b>-dstg-lint</b> &lt;#ghc-flag-dstg-lint&gt;</b></dt> 
<dd>STG pass sanity checking</dd> 
<dt><b><b>-dsuppress-all</b> &lt;#ghc-flag-dsuppress-all&gt;</b></dt> 
<dd>In dumps, suppress everything (except for uniques) that is suppressible.</dd> 
<dt><b><b>-dsuppress-coercion-types</b> &lt;#ghc-flag-dsuppress-coercion-types&gt;</b></dt> 
<dd>Suppress the printing of coercion types in Core dumps to make them shorter</dd> 
<dt><b><b>-dsuppress-coercions</b> &lt;#ghc-flag-dsuppress-coercions&gt;</b></dt> 
<dd>Suppress the printing of coercions in Core dumps to make them shorter</dd> 
<dt><b><b>-dsuppress-core-sizes</b> &lt;#ghc-flag-dsuppress-core-sizes&gt;</b></dt> 
<dd>Suppress the printing of core size stats per binding (since 9.4)</dd> 
<dt><b><b>-dsuppress-idinfo</b> &lt;#ghc-flag-dsuppress-idinfo&gt;</b></dt> 
<dd>Suppress extended information about identifiers where they are bound</dd> 
<dt><b><b>-dsuppress-module-prefixes</b> &lt;#ghc-flag-dsuppress-module-prefixes&gt;</b></dt> 
<dd>Suppress the printing of module qualification prefixes</dd> 
<dt><b><b>-dsuppress-stg-free-vars</b> &lt;#ghc-flag-dsuppress-stg-free-vars&gt;</b></dt> 
<dd>Suppress the printing of closure free variable lists in STG output</dd> 
<dt><b><b>-dsuppress-stg-reps</b> &lt;#ghc-flag-dsuppress-stg-reps&gt;</b></dt> 
<dd>Suppress rep annotations on STG args.</dd> 
<dt><b><b>-dsuppress-ticks</b> &lt;#ghc-flag-dsuppress-ticks&gt;</b></dt> 
<dd>Suppress &quot;ticks&quot; in the pretty-printer output.</dd> 
<dt><b><b>-dsuppress-timestamps</b> &lt;#ghc-flag-dsuppress-timestamps&gt;</b></dt> 
<dd>Suppress timestamps in dumps</dd> 
<dt><b><b>-dsuppress-type-applications</b> &lt;#ghc-flag-dsuppress-type-applications&gt;</b></dt> 
<dd>Suppress type applications</dd> 
<dt><b><b>-dsuppress-type-signatures</b> &lt;#ghc-flag-dsuppress-type-signatures&gt;</b></dt> 
<dd>Suppress type signatures</dd> 
<dt><b><b>-dsuppress-unfoldings</b> &lt;#ghc-flag-dsuppress-unfoldings&gt;</b></dt> 
<dd>Suppress the printing of the stable unfolding of a variable at its binding site</dd> 
<dt><b><b>-dsuppress-uniques</b> &lt;#ghc-flag-dsuppress-uniques&gt;</b></dt> 
<dd>Suppress the printing of uniques in debug output (easier to use <b>diff</b>)</dd> 
<dt><b><b>-dsuppress-var-kinds</b> &lt;#ghc-flag-dsuppress-var-kinds&gt;</b></dt> 
<dd>Suppress the printing of variable kinds</dd> 
<dt><b><b>-dtag-inference-checks</b> &lt;#ghc-flag-dtag-inference-checks&gt;</b></dt> 
<dd>Affirm tag inference results are correct at runtime.</dd> 
<dt><b><b>-dth-dec-file</b> &lt;#ghc-flag-dth-dec-file&gt;</b></dt> 
<dd>Dump evaluated TH declarations into <i>*.th.hs</i> files</dd> 
<dt><b><b>-dunique-increment=⟨i⟩</b> &lt;#ghc-flag-dunique-increment-i&gt;</b></dt> 
<dd>Set the increment for the generated <b>Unique</b>'s to ⟨i⟩.</dd> 
<dt><b><b>-dverbose-core2core</b> &lt;#ghc-flag-dverbose-core2core&gt;</b></dt> 
<dd>Show output from each core-to-core pass</dd> 
<dt><b><b>-dverbose-stg2stg</b> &lt;#ghc-flag-dverbose-stg2stg&gt;</b></dt> 
<dd>Show output from each STG-to-STG pass</dd> 
<dt><b><b>-falignment-sanitisation</b> &lt;#ghc-flag-falignment-sanitisation&gt;</b></dt> 
<dd>Compile with alignment checks for all info table dereferences.</dd> 
<dt><b><b>-fcatch-nonexhaustive-cases</b> &lt;#ghc-flag-fcatch-nonexhaustive-cases&gt;</b></dt> 
<dd>Add a default <b>error</b> alternative to case expressions without a default alternative.</dd> 
<dt><b><b>-fcheck-prim-bounds</b> &lt;#ghc-flag-fcheck-prim-bounds&gt;</b></dt> 
<dd>Instrument array primops with bounds checks.</dd> 
<dt><b><b>-fcmm-thread-sanitizer</b> &lt;#ghc-flag-fcmm-thread-sanitizer&gt;</b></dt> 
<dd>Enable ThreadSanitizer instrumentation of memory accesses.</dd> 
<dt><b><b>-fdistinct-constructor-tables</b> &lt;#ghc-flag-fdistinct-constructor-tables&gt;</b></dt> 
<dd>Generate a fresh info table for each usage of a data constructor.</dd> 
<dt><b><b>-fdump-with-ways</b> &lt;#ghc-flag-fdump-with-ways&gt;</b></dt> 
<dd>Include the tag of the enabled ways in the extension of dump files.</dd> 
<dt><b><b>-finfo-table-map</b> &lt;#ghc-flag-finfo-table-map&gt;</b></dt> 
<dd>Embed a lookup table in the generated binary which maps the address of an info table to the source position the closure originated from.</dd> 
<dt><b><b>-finfo-table-map-with-fallback</b> &lt;#ghc-flag--fno-info-table-map-with-fallback&gt;</b></dt> 
<dd>Include info tables with no source location information in the info table map.</dd> 
<dt><b><b>-finfo-table-map-with-stack</b> &lt;#ghc-flag--fno-info-table-map-with-stack&gt;</b></dt> 
<dd>Include info tables for <b>STACK</b> closures in the info table map.</dd> 
<dt><b><b>-fllvm-fill-undef-with-garbage</b> &lt;#ghc-flag-fllvm-fill-undef-with-garbage&gt;</b></dt> 
<dd>Intruct LLVM to fill dead STG registers with garbage</dd> 
<dt><b><b>-fno-info-table-map-with-fallback</b> &lt;#ghc-flag-fno-info-table-map-with-fallback&gt;</b></dt> 
<dd>Omit info tables with no source location information from the info table map.</dd> 
<dt><b><b>-fno-info-table-map-with-stack</b> &lt;#ghc-flag-fno-info-table-map-with-stack&gt;</b></dt> 
<dd>Omit info tables for <b>STACK</b> closures from the info table map.</dd> 
<dt><b><b>-forig-thunk-info</b> &lt;#ghc-flag-forig-thunk-info&gt;</b></dt> 
<dd>Generate <b>stg_orig_thunk_info</b> stack frames on thunk entry</dd> 
<dt><b><b>-fproc-alignment</b> &lt;#ghc-flag-fproc-alignment&gt;</b></dt> 
<dd>Align functions at given boundary.</dd> 
<dt><b><b>-funoptimized-core-for-interpreter</b> &lt;#ghc-flag-funoptimized-core-for-interpreter&gt;</b></dt> 
<dd>Disable optimizations with the interpreter</dd> 
<dt><b><b>-g</b> &lt;#ghc-flag-g&gt;</b></dt> 
<dd>Produce DWARF debug information in compiled object files. ⟨n⟩ can be 0, 1, or 2, with higher numbers producing richer output. If ⟨n⟩ is omitted, level 2 is assumed.</dd>
</dl><h3>C pre-processor</h3> <dl> 
<dt><b><b>-cpp</b> &lt;#ghc-flag-cpp&gt;</b></dt> 
<dd>Run the C pre-processor on Haskell source files</dd> 
<dt><b><b>-D⟨symbol⟩[=⟨value⟩]</b> &lt;#ghc-flag-Dsymbol-value&gt;</b></dt> 
<dd>Define a symbol in the C pre-processor</dd> 
<dt><b><b>-I⟨dir⟩</b> &lt;#ghc-flag-Idir&gt;</b></dt> 
<dd>Add ⟨dir⟩ to the directory search list for <b>#include</b> files</dd> 
<dt><b><b>-U⟨symbol⟩</b> &lt;#ghc-flag-Usymbol&gt;</b></dt> 
<dd>Undefine a symbol in the C pre-processor</dd>
</dl><h3>Finding imports</h3> <dl> 
<dt><b><b>-i</b> &lt;#ghc-flag-i&gt;</b></dt> 
<dd>Empty the import directory list</dd> 
<dt><b><b>-i⟨dir⟩[:⟨dir⟩]*</b> &lt;#ghc-flag-idir-dir&gt;</b></dt> 
<dd>add ⟨dir⟩, ⟨dir2⟩, etc. to import path</dd>
</dl><h3>Interactive mode</h3> <dl> 
<dt><b><b>-fbreak-on-error</b> &lt;#ghc-flag-fbreak-on-error&gt;</b></dt> 
<dd>Break on uncaught exceptions and errors &lt;#ghci-debugger-exceptions&gt;</dd> 
<dt><b><b>-fbreak-on-exception</b> &lt;#ghc-flag-fbreak-on-exception&gt;</b></dt> 
<dd>Break on any exception thrown &lt;#ghci-debugger-exceptions&gt;</dd> 
<dt><b><b>-fbreak-points</b> &lt;#ghc-flag-fbreak-points&gt;</b></dt> 
<dd>Insert breakpoints in the GHCi debugger &lt;#ghci-debugger&gt;</dd> 
<dt><b><b>-fghci-hist-size=⟨n⟩</b> &lt;#ghc-flag-fghci-hist-size-n&gt;</b></dt> 
<dd>Set the number of entries GHCi keeps for <b>:history</b>. See The GHCi Debugger &lt;#ghci-debugger&gt;.</dd> 
<dt><b><b>-fghci-leak-check</b> &lt;#ghc-flag-fghci-leak-check&gt;</b></dt> 
<dd>(Debugging only) check for space leaks when loading new modules in GHCi.</dd> 
<dt><b><b>-fimplicit-import-qualified</b> &lt;#ghc-flag-fimplicit-import-qualified&gt;</b></dt> 
<dd>Put in scope qualified identifiers for every loaded module</dd> 
<dt><b><b>-flocal-ghci-history</b> &lt;#ghc-flag-flocal-ghci-history&gt;</b></dt> 
<dd>Use current directory for the GHCi command history file <b>.ghci-history</b>.</dd> 
<dt><b><b>-fno-it</b> &lt;#ghc-flag-fno-it&gt;</b></dt> 
<dd>No longer set the special variable <b>it</b>.</dd> 
<dt><b><b>-fprint-bind-result</b> &lt;#ghc-flag-fprint-bind-result&gt;</b></dt> 
<dd>Turn on printing of binding results in GHCi &lt;#ghci-stmts&gt;</dd> 
<dt><b><b>-fprint-evld-with-show</b> &lt;#ghc-flag-fprint-evld-with-show&gt;</b></dt> 
<dd>Instruct <b>:print</b> &lt;#ghci-cmd-print&gt; to use <b>Show</b> instances where possible.</dd> 
<dt><b><b>-fshow-loaded-modules</b> &lt;#ghc-flag-fshow-loaded-modules&gt;</b></dt> 
<dd>Show the names of modules that GHCi loaded after a <b>:load</b> &lt;#ghci-cmd-load&gt; command.</dd> 
<dt><b><b>-ghci-script</b> &lt;#ghc-flag-ghci-script&gt;</b></dt> 
<dd>Read additional <b>.ghci</b> files</dd> 
<dt><b><b>-ignore-dot-ghci</b> &lt;#ghc-flag-ignore-dot-ghci&gt;</b></dt> 
<dd>Disable reading of <b>.ghci</b> files</dd> 
<dt><b><b>-interactive-print ⟨name⟩</b> &lt;#ghc-flag-interactive-print-name&gt;</b></dt> 
<dd>Select the function to use for printing evaluated expressions in GHCi &lt;#ghci-interactive-print&gt;</dd>
</dl><h3>Interface files</h3> <dl> 
<dt><b><b>--show-iface ⟨file⟩</b> &lt;#ghc-flag-show-iface-file&gt;</b></dt> 
<dd>See Modes of operation &lt;#modes&gt;.</dd> 
<dt><b><b>-ddump-hi</b> &lt;#ghc-flag-ddump-hi&gt;</b></dt> 
<dd>Dump the new interface to stdout</dd> 
<dt><b><b>-ddump-hi-diffs</b> &lt;#ghc-flag-ddump-hi-diffs&gt;</b></dt> 
<dd>Show the differences vs. the old interface</dd> 
<dt><b><b>-ddump-minimal-imports</b> &lt;#ghc-flag-ddump-minimal-imports&gt;</b></dt> 
<dd>Dump a minimal set of imports</dd>
</dl><h3>Keeping intermediate files</h3> <dl> 
<dt><b><b>-keep-hc-file</b> &lt;#ghc-flag-keep-hc-file&gt;</b></dt> 
<dd>Retain intermediate <b>.hc</b> files.</dd> 
<dt><b><b>-keep-hi-files</b> &lt;#ghc-flag-keep-hi-files&gt;</b></dt> 
<dd>Retain intermediate <b>.hi</b> files (the default).</dd> 
<dt><b><b>-keep-hscpp-file</b> &lt;#ghc-flag-keep-hscpp-file&gt;</b></dt> 
<dd>Retain intermediate <b>.hscpp</b> files.</dd> 
<dt><b><b>-keep-llvm-file</b> &lt;#ghc-flag-keep-llvm-file&gt;</b></dt> 
<dd>Retain intermediate LLVM <b>.ll</b> files. Implies <b>-fllvm</b> &lt;#ghc-flag-fllvm&gt;.</dd> 
<dt><b><b>-keep-o-files</b> &lt;#ghc-flag-keep-o-files&gt;</b></dt> 
<dd>Retain intermediate <b>.o</b> files (the default).</dd> 
<dt><b><b>-keep-s-file</b> &lt;#ghc-flag-keep-s-file&gt;</b></dt> 
<dd>Retain intermediate <b>.s</b> files.</dd> 
<dt><b><b>-keep-tmp-files</b> &lt;#ghc-flag-keep-tmp-files&gt;</b></dt> 
<dd>Retain all intermediate temporary files.</dd>
</dl><h3>Language options</h3> <dl> 
<dt><b><b>-XAllowAmbiguousTypes</b> &lt;#extension-AllowAmbiguousTypes&gt;</b></dt> 
<dd>Allow the user to write ambiguous types, and the type inference engine to infer them.</dd> 
<dt><b><b>-XApplicativeDo</b> &lt;#extension-ApplicativeDo&gt;</b></dt> 
<dd>Enable Applicative do-notation desugaring</dd> 
<dt><b><b>-XArrows</b> &lt;#extension-Arrows&gt;</b></dt> 
<dd>Enable arrow notation extension</dd> 
<dt><b><b>-XBangPatterns</b> &lt;#extension-BangPatterns&gt;</b></dt> 
<dd>Enable bang patterns.</dd> 
<dt><b><b>-XBinaryLiterals</b> &lt;#extension-BinaryLiterals&gt;</b></dt> 
<dd>Enable support for binary literals.</dd> 
<dt><b><b>-XBlockArguments</b> &lt;#extension-BlockArguments&gt;</b></dt> 
<dd>Allow <b>do</b> blocks and other constructs as function arguments.</dd> 
<dt><b><b>-XCApiFFI</b> &lt;#extension-CApiFFI&gt;</b></dt> 
<dd>Enable the CAPI calling convention.</dd> 
<dt><b><b>-XConstrainedClassMethods</b> &lt;#extension-ConstrainedClassMethods&gt;</b></dt> 
<dd>Enable constrained class methods. Implied by <b>MultiParamTypeClasses</b> &lt;#extension-MultiParamTypeClasses&gt;.</dd> 
<dt><b><b>-XConstraintKinds</b> &lt;#extension-ConstraintKinds&gt;</b></dt> 
<dd>Enable a kind of constraints.</dd> 
<dt><b><b>-XCPP</b> &lt;#extension-CPP&gt;</b></dt> 
<dd>Enable the C preprocessor.</dd> 
<dt><b><b>-XCUSKs</b> &lt;#extension-CUSKs&gt;</b></dt> 
<dd>Enable detection of complete user-supplied kind signatures.</dd> 
<dt><b><b>-XDataKinds</b> &lt;#extension-DataKinds&gt;</b></dt> 
<dd>Enable datatype promotion.</dd> 
<dt><b><b>-XDatatypeContexts</b> &lt;#extension-DatatypeContexts&gt;</b></dt> 
<dd>Allow contexts on <b>data</b> types.</dd> 
<dt><b><b>-XDeepSubsumption</b> &lt;#extension-DeepSubsumption&gt;</b></dt> 
<dd>Enable deep subsumption</dd> 
<dt><b><b>-XDefaultSignatures</b> &lt;#extension-DefaultSignatures&gt;</b></dt> 
<dd>Enable default signatures.</dd> 
<dt><b><b>-XDeriveAnyClass</b> &lt;#extension-DeriveAnyClass&gt;</b></dt> 
<dd>Enable deriving for any class.</dd> 
<dt><b><b>-XDeriveDataTypeable</b> &lt;#extension-DeriveDataTypeable&gt;</b></dt> 
<dd>Enable deriving for the <b>Data</b> class.</dd> 
<dt><b><b>-XDeriveFoldable</b> &lt;#extension-DeriveFoldable&gt;</b></dt> 
<dd>Enable deriving for the Foldable class. Implied by <b>DeriveTraversable</b> &lt;#extension-DeriveTraversable&gt;.</dd> 
<dt><b><b>-XDeriveFunctor</b> &lt;#extension-DeriveFunctor&gt;</b></dt> 
<dd>Enable deriving for the Functor class. Implied by <b>DeriveTraversable</b> &lt;#extension-DeriveTraversable&gt;.</dd> 
<dt><b><b>-XDeriveGeneric</b> &lt;#extension-DeriveGeneric&gt;</b></dt> 
<dd>Enable deriving for the Generic class.</dd> 
<dt><b><b>-XDeriveLift</b> &lt;#extension-DeriveLift&gt;</b></dt> 
<dd>Enable deriving for the Lift class</dd> 
<dt><b><b>-XDeriveTraversable</b> &lt;#extension-DeriveTraversable&gt;</b></dt> 
<dd>Enable deriving for the Traversable class. Implies <b>DeriveFunctor</b> &lt;#extension-DeriveFunctor&gt; and <b>DeriveFoldable</b> &lt;#extension-DeriveFoldable&gt;.</dd> 
<dt><b><b>-XDerivingStrategies</b> &lt;#extension-DerivingStrategies&gt;</b></dt> 
<dd>Enables deriving strategies.</dd> 
<dt><b><b>-XDerivingVia</b> &lt;#extension-DerivingVia&gt;</b></dt> 
<dd>Enable deriving instances <b>via</b> types of the same runtime representation. Implies <b>DerivingStrategies</b> &lt;#extension-DerivingStrategies&gt;.</dd> 
<dt><b><b>-XDisambiguateRecordFields</b> &lt;#extension-DisambiguateRecordFields&gt;</b></dt> 
<dd>Enable record field disambiguation. Implied by <b>RecordWildCards</b> &lt;#extension-RecordWildCards&gt;.</dd> 
<dt><b><b>-XDuplicateRecordFields</b> &lt;#extension-DuplicateRecordFields&gt;</b></dt> 
<dd>Allow definition of record types with identically-named fields.</dd> 
<dt><b><b>-XEmptyCase</b> &lt;#extension-EmptyCase&gt;</b></dt> 
<dd>Allow empty case alternatives.</dd> 
<dt><b><b>-XEmptyDataDecls</b> &lt;#extension-EmptyDataDecls&gt;</b></dt> 
<dd>Allow definition of empty <b>data</b> types.</dd> 
<dt><b><b>-XEmptyDataDeriving</b> &lt;#extension-EmptyDataDeriving&gt;</b></dt> 
<dd>Allow deriving instances of standard type classes for empty data types.</dd> 
<dt><b><b>-XExistentialQuantification</b> &lt;#extension-ExistentialQuantification&gt;</b></dt> 
<dd>Enable liberalised type synonyms.</dd> 
<dt><b><b>-XExplicitForAll</b> &lt;#extension-ExplicitForAll&gt;</b></dt> 
<dd>Enable explicit universal quantification. Implied by <b>ScopedTypeVariables</b> &lt;#extension-ScopedTypeVariables&gt;, <b>LiberalTypeSynonyms</b> &lt;#extension-LiberalTypeSynonyms&gt;, <b>RankNTypes</b> &lt;#extension-RankNTypes&gt; and <b>ExistentialQuantification</b> &lt;#extension-ExistentialQuantification&gt;.</dd> 
<dt><b><b>-XExplicitNamespaces</b> &lt;#extension-ExplicitNamespaces&gt;</b></dt> 
<dd>Enable using the keyword <b>type</b> to specify the namespace of entries in imports and exports (Explicit namespaces in import/export &lt;#explicit-namespaces&gt;). Implied by <b>TypeOperators</b> &lt;#extension-TypeOperators&gt; and <b>TypeFamilies</b> &lt;#extension-TypeFamilies&gt;.</dd> 
<dt><b><b>-XExtendedDefaultRules</b> &lt;#extension-ExtendedDefaultRules&gt;</b></dt> 
<dd>Use GHCi's extended default rules in a normal module.</dd> 
<dt><b><b>-XExtendedLiterals</b> &lt;#extension-ExtendedLiterals&gt;</b></dt> 
<dd>Enable numeric literal postfix syntax for unboxed integers.</dd> 
<dt><b><b>-XFieldSelectors</b> &lt;#extension-FieldSelectors&gt;</b></dt> 
<dd>Control visibility of field selector functions.</dd> 
<dt><b><b>-XFlexibleContexts</b> &lt;#extension-FlexibleContexts&gt;</b></dt> 
<dd>Remove some restrictions on class contexts</dd> 
<dt><b><b>-XFlexibleInstances</b> &lt;#extension-FlexibleInstances&gt;</b></dt> 
<dd>Enable flexible instances. Implies <b>TypeSynonymInstances</b> &lt;#extension-TypeSynonymInstances&gt;.</dd> 
<dt><b><b>-XForeignFunctionInterface</b> &lt;#extension-ForeignFunctionInterface&gt;</b></dt> 
<dd>Enable foreign function interface.</dd> 
<dt><b><b>-XFunctionalDependencies</b> &lt;#extension-FunctionalDependencies&gt;</b></dt> 
<dd>Enable functional dependencies. Implies <b>MultiParamTypeClasses</b> &lt;#extension-MultiParamTypeClasses&gt;.</dd> 
<dt><b><b>-XGADTs</b> &lt;#extension-GADTs&gt;</b></dt> 
<dd>Enable generalised algebraic data types. Implies <b>GADTSyntax</b> &lt;#extension-GADTSyntax&gt; and <b>MonoLocalBinds</b> &lt;#extension-MonoLocalBinds&gt;.</dd> 
<dt><b><b>-XGADTSyntax</b> &lt;#extension-GADTSyntax&gt;</b></dt> 
<dd>Enable generalised algebraic data type syntax.</dd> 
<dt><b><b>-XGeneralisedNewtypeDeriving</b> &lt;#extension-GeneralisedNewtypeDeriving&gt;</b></dt> 
<dd>Enable newtype deriving.</dd> 
<dt><b><b>-XGeneralizedNewtypeDeriving</b> &lt;#extension-GeneralisedNewtypeDeriving&gt;</b></dt> 
<dd>Enable newtype deriving.</dd> 
<dt><b><b>-XGHC2021</b> &lt;#extension-GHC2021&gt;</b></dt> 
<dd>Use GHC’s set of default language extensions from 2021</dd> 
<dt><b><b>-XGHC2024</b> &lt;#extension-GHC2024&gt;</b></dt> 
<dd>Use GHC’s set of default language extensions from 2024</dd> 
<dt><b><b>-XGHCForeignImportPrim</b> &lt;#extension-GHCForeignImportPrim&gt;</b></dt> 
<dd>Enable prim calling convention. Intended for internal use only.</dd> 
<dt><b><b>-XHaskell2010</b> &lt;#extension-Haskell2010&gt;</b></dt> 
<dd>Use the Haskell 2010 language edition.</dd> 
<dt><b><b>-XHaskell98</b> &lt;#extension-Haskell98&gt;</b></dt> 
<dd>Use the Haskell 98 language edition.</dd> 
<dt><b><b>-XHexFloatLiterals</b> &lt;#extension-HexFloatLiterals&gt;</b></dt> 
<dd>Enable support for hexadecimal floating point literals &lt;#hex-float-literals&gt;.</dd> 
<dt><b><b>-XImplicitParams</b> &lt;#extension-ImplicitParams&gt;</b></dt> 
<dd>Enable Implicit Parameters.</dd> 
<dt><b><b>-XImportQualifiedPost</b> &lt;#extension-ImportQualifiedPost&gt;</b></dt> 
<dd><b>ImportQualifiedPost</b> allows the syntax <b>import M qualified</b></dd> 
<dt><b><b>-XImpredicativeTypes</b> &lt;#extension-ImpredicativeTypes&gt;</b></dt> 
<dd>Enable impredicative types. Implies <b>RankNTypes</b> &lt;#extension-RankNTypes&gt;.</dd> 
<dt><b><b>-XIncoherentInstances</b> &lt;#extension-IncoherentInstances&gt;</b></dt> 
<dd>Enable incoherent instances. Implies <b>OverlappingInstances</b> &lt;#extension-OverlappingInstances&gt;.</dd> 
<dt><b><b>-XInstanceSigs</b> &lt;#extension-InstanceSigs&gt;</b></dt> 
<dd>Enable instance signatures.</dd> 
<dt><b><b>-XInterruptibleFFI</b> &lt;#extension-InterruptibleFFI&gt;</b></dt> 
<dd>Enable interruptible FFI.</dd> 
<dt><b><b>-XKindSignatures</b> &lt;#extension-KindSignatures&gt;</b></dt> 
<dd>Enable kind signatures. Implied by <b>TypeFamilies</b> &lt;#extension-TypeFamilies&gt; and <b>PolyKinds</b> &lt;#extension-PolyKinds&gt;.</dd> 
<dt><b><b>-XLambdaCase</b> &lt;#extension-LambdaCase&gt;</b></dt> 
<dd>Enable lambda-case expressions.</dd> 
<dt><b><b>-XLexicalNegation</b> &lt;#extension-LexicalNegation&gt;</b></dt> 
<dd>Use whitespace to determine whether the minus sign stands for negation or subtraction.</dd> 
<dt><b><b>-XLiberalTypeSynonyms</b> &lt;#extension-LiberalTypeSynonyms&gt;</b></dt> 
<dd>Enable liberalised type synonyms.</dd> 
<dt><b><b>-XLinearTypes</b> &lt;#extension-LinearTypes&gt;</b></dt> 
<dd>Enable linear types. Implies <b>MonoLocalBinds</b> &lt;#extension-MonoLocalBinds&gt;.</dd> 
<dt><b><b>-XListTuplePuns</b> &lt;#extension-ListTuplePuns&gt;</b></dt> 
<dd>Enable punning for list, tuple and sum types.</dd> 
<dt><b><b>-XMagicHash</b> &lt;#extension-MagicHash&gt;</b></dt> 
<dd>Allow <b>#</b> as a postfix modifier on identifiers.</dd> 
<dt><b><b>-XMonadComprehensions</b> &lt;#extension-MonadComprehensions&gt;</b></dt> 
<dd>Enable monad comprehensions.</dd> 
<dt><b><b>-XMonoLocalBinds</b> &lt;#extension-MonoLocalBinds&gt;</b></dt> 
<dd>Enable do not generalise local bindings. Implied by <b>TypeFamilies</b> &lt;#extension-TypeFamilies&gt; and <b>GADTs</b> &lt;#extension-GADTs&gt;.</dd> 
<dt><b><b>-XMultiParamTypeClasses</b> &lt;#extension-MultiParamTypeClasses&gt;</b></dt> 
<dd>Enable multi parameter type classes. Implied by <b>FunctionalDependencies</b> &lt;#extension-FunctionalDependencies&gt;. Implies <b>ConstrainedClassMethods</b> &lt;#extension-ConstrainedClassMethods&gt;.</dd> 
<dt><b><b>-XMultiWayIf</b> &lt;#extension-MultiWayIf&gt;</b></dt> 
<dd>Enable multi-way if-expressions.</dd> 
<dt><b><b>-XNamedFieldPuns</b> &lt;#extension-NamedFieldPuns&gt;</b></dt> 
<dd>Enable record puns.</dd> 
<dt><b><b>-XNamedWildCards</b> &lt;#extension-NamedWildCards&gt;</b></dt> 
<dd>Enable named wildcards.</dd> 
<dt><b><b>-XNegativeLiterals</b> &lt;#extension-NegativeLiterals&gt;</b></dt> 
<dd>Enable support for negative literals.</dd> 
<dt><b><b>-XNoImplicitPrelude</b> &lt;#extension-NoImplicitPrelude&gt;</b></dt> 
<dd>Don't implicitly <b>import Prelude</b>. Implied by <b>RebindableSyntax</b> &lt;#extension-RebindableSyntax&gt;.</dd> 
<dt><b><b>-XNoMonomorphismRestriction</b> &lt;#extension-NoMonomorphismRestriction&gt;</b></dt> 
<dd>Disable the monomorphism restriction.</dd> 
<dt><b><b>-XNondecreasingIndentation</b> &lt;#extension-NondecreasingIndentation&gt;</b></dt> 
<dd>Allow nested contexts to be at the same indentation level as its enclosing context.</dd> 
<dt><b><b>-XNoPatternGuards</b> &lt;#extension-NoPatternGuards&gt;</b></dt> 
<dd>Disable pattern guards. Implied by <b>Haskell98</b> &lt;#extension-Haskell98&gt;.</dd> 
<dt><b><b>-XNoTraditionalRecordSyntax</b> &lt;#extension-NoTraditionalRecordSyntax&gt;</b></dt> 
<dd>Disable support for traditional record syntax (as supported by Haskell 98) <b>C {f = x}</b></dd> 
<dt><b><b>-XNPlusKPatterns</b> &lt;#extension-NPlusKPatterns&gt;</b></dt> 
<dd>Enable support for <b>n+k</b> patterns. Implied by <b>Haskell98</b> &lt;#extension-Haskell98&gt;.</dd> 
<dt><b><b>-XNullaryTypeClasses</b> &lt;#extension-NullaryTypeClasses&gt;</b></dt> 
<dd>Deprecated, does nothing. nullary (no parameter) type classes are now enabled using <b>MultiParamTypeClasses</b> &lt;#extension-MultiParamTypeClasses&gt;.</dd> 
<dt><b><b>-XNumDecimals</b> &lt;#extension-NumDecimals&gt;</b></dt> 
<dd>Enable support for 'fractional' integer literals.</dd> 
<dt><b><b>-XNumericUnderscores</b> &lt;#extension-NumericUnderscores&gt;</b></dt> 
<dd>Enable support for numeric underscores &lt;#numeric-underscores&gt;.</dd> 
<dt><b><b>-XOverlappingInstances</b> &lt;#extension-OverlappingInstances&gt;</b></dt> 
<dd>Enable overlapping instances.</dd> 
<dt><b><b>-XOverloadedLabels</b> &lt;#extension-OverloadedLabels&gt;</b></dt> 
<dd>Enable overloaded labels.</dd> 
<dt><b><b>-XOverloadedLists</b> &lt;#extension-OverloadedLists&gt;</b></dt> 
<dd>Enable overloaded lists.</dd> 
<dt><b><b>-XOverloadedRecordDot</b> &lt;#extension-OverloadedRecordDot&gt;</b></dt> 
<dd>Record '.' syntax</dd> 
<dt><b><b>-XOverloadedRecordUpdate</b> &lt;#extension-OverloadedRecordUpdate&gt;</b></dt> 
<dd>Record '.' syntax record updates</dd> 
<dt><b><b>-XOverloadedStrings</b> &lt;#extension-OverloadedStrings&gt;</b></dt> 
<dd>Enable overloaded string literals.</dd> 
<dt><b><b>-XPackageImports</b> &lt;#extension-PackageImports&gt;</b></dt> 
<dd>Enable package-qualified imports.</dd> 
<dt><b><b>-XParallelListComp</b> &lt;#extension-ParallelListComp&gt;</b></dt> 
<dd>Enable parallel list comprehensions.</dd> 
<dt><b><b>-XPartialTypeSignatures</b> &lt;#extension-PartialTypeSignatures&gt;</b></dt> 
<dd>Enable partial type signatures.</dd> 
<dt><b><b>-XPatternSynonyms</b> &lt;#extension-PatternSynonyms&gt;</b></dt> 
<dd>Enable pattern synonyms.</dd> 
<dt><b><b>-XPolyKinds</b> &lt;#extension-PolyKinds&gt;</b></dt> 
<dd>Enable kind polymorphism. Implies <b>KindSignatures</b> &lt;#extension-KindSignatures&gt;.</dd> 
<dt><b><b>-XPostfixOperators</b> &lt;#extension-PostfixOperators&gt;</b></dt> 
<dd>Enable postfix operators.</dd> 
<dt><b><b>-XQualifiedDo</b> &lt;#extension-QualifiedDo&gt;</b></dt> 
<dd>Enable qualified do-notation desugaring.</dd> 
<dt><b><b>-XQuantifiedConstraints</b> &lt;#extension-QuantifiedConstraints&gt;</b></dt> 
<dd>Allow <b>forall</b> quantifiers in constraints.</dd> 
<dt><b><b>-XQuasiQuotes</b> &lt;#extension-QuasiQuotes&gt;</b></dt> 
<dd>Enable quasiquotation.</dd> 
<dt><b><b>-XRank2Types</b> &lt;#extension-Rank2Types&gt;</b></dt> 
<dd>Enable rank-2 types. Synonym for <b>RankNTypes</b> &lt;#extension-RankNTypes&gt;.</dd> 
<dt><b><b>-XRankNTypes</b> &lt;#extension-RankNTypes&gt;</b></dt> 
<dd>Enable rank-N types. Implied by <b>ImpredicativeTypes</b> &lt;#extension-ImpredicativeTypes&gt;.</dd> 
<dt><b><b>-XRebindableSyntax</b> &lt;#extension-RebindableSyntax&gt;</b></dt> 
<dd>Employ rebindable syntax. Implies <b>NoImplicitPrelude</b> &lt;#extension-NoImplicitPrelude&gt;.</dd> 
<dt><b><b>-XRecordWildCards</b> &lt;#extension-RecordWildCards&gt;</b></dt> 
<dd>Enable record wildcards. Implies <b>DisambiguateRecordFields</b> &lt;#extension-DisambiguateRecordFields&gt;.</dd> 
<dt><b><b>-XRecursiveDo</b> &lt;#extension-RecursiveDo&gt;</b></dt> 
<dd>Enable recursive do (mdo) notation.</dd> 
<dt><b><b>-XRequiredTypeArguments</b> &lt;#extension-RequiredTypeArguments&gt;</b></dt> 
<dd>Enable required type arguments in terms.</dd> 
<dt><b><b>-XRoleAnnotations</b> &lt;#extension-RoleAnnotations&gt;</b></dt> 
<dd>Enable role annotations.</dd> 
<dt><b><b>-XSafe</b> &lt;#extension-Safe&gt;</b></dt> 
<dd>Enable the Safe Haskell &lt;#safe-haskell&gt; Safe mode.</dd> 
<dt><b><b>-XScopedTypeVariables</b> &lt;#extension-ScopedTypeVariables&gt;</b></dt> 
<dd>Enable lexically-scoped type variables.</dd> 
<dt><b><b>-XStandaloneDeriving</b> &lt;#extension-StandaloneDeriving&gt;</b></dt> 
<dd>Enable standalone deriving.</dd> 
<dt><b><b>-XStandaloneKindSignatures</b> &lt;#extension-StandaloneKindSignatures&gt;</b></dt> 
<dd>Allow the use of standalone kind signatures.</dd> 
<dt><b><b>-XStarIsType</b> &lt;#extension-StarIsType&gt;</b></dt> 
<dd>Treat <b>*</b> as <b>Data.Kind.Type</b>.</dd> 
<dt><b><b>-XStaticPointers</b> &lt;#extension-StaticPointers&gt;</b></dt> 
<dd>Enable static pointers.</dd> 
<dt><b><b>-XStrict</b> &lt;#extension-Strict&gt;</b></dt> 
<dd>Make bindings in the current module strict by default.</dd> 
<dt><b><b>-XStrictData</b> &lt;#extension-StrictData&gt;</b></dt> 
<dd>Enable default strict datatype fields.</dd> 
<dt><b><b>-XTemplateHaskell</b> &lt;#extension-TemplateHaskell&gt;</b></dt> 
<dd>Enable Template Haskell.</dd> 
<dt><b><b>-XTemplateHaskellQuotes</b> &lt;#extension-TemplateHaskellQuotes&gt;</b></dt> 
<dd>Enable quotation subset of Template Haskell &lt;#template-haskell&gt;.</dd> 
<dt><b><b>-XTransformListComp</b> &lt;#extension-TransformListComp&gt;</b></dt> 
<dd>Enable generalised list comprehensions.</dd> 
<dt><b><b>-XTrustworthy</b> &lt;#extension-Trustworthy&gt;</b></dt> 
<dd>Enable the Safe Haskell &lt;#safe-haskell&gt; Trustworthy mode.</dd> 
<dt><b><b>-XTupleSections</b> &lt;#extension-TupleSections&gt;</b></dt> 
<dd>Enable tuple sections.</dd> 
<dt><b><b>-XTypeAbstractions</b> &lt;#extension-TypeAbstractions&gt;</b></dt> 
<dd>Enable type abstraction syntax in patterns and type variable binders.</dd> 
<dt><b><b>-XTypeApplications</b> &lt;#extension-TypeApplications&gt;</b></dt> 
<dd>Enable type application syntax in terms and types.</dd> 
<dt><b><b>-XTypeData</b> &lt;#extension-TypeData&gt;</b></dt> 
<dd>Enable type data declarations.</dd> 
<dt><b><b>-XTypeFamilies</b> &lt;#extension-TypeFamilies&gt;</b></dt> 
<dd>Enable type families. Implies <b>ExplicitNamespaces</b> &lt;#extension-ExplicitNamespaces&gt;, <b>KindSignatures</b> &lt;#extension-KindSignatures&gt;, and <b>MonoLocalBinds</b> &lt;#extension-MonoLocalBinds&gt;.</dd> 
<dt><b><b>-XTypeFamilyDependencies</b> &lt;#extension-TypeFamilyDependencies&gt;</b></dt> 
<dd>Enable injective type families. Implies <b>TypeFamilies</b> &lt;#extension-TypeFamilies&gt;.</dd> 
<dt><b><b>-XTypeInType</b> &lt;#extension-TypeInType&gt;</b></dt> 
<dd>Deprecated. Enable kind polymorphism and datatype promotion.</dd> 
<dt><b><b>-XTypeOperators</b> &lt;#extension-TypeOperators&gt;</b></dt> 
<dd>Enable type operators. Implies <b>ExplicitNamespaces</b> &lt;#extension-ExplicitNamespaces&gt;.</dd> 
<dt><b><b>-XTypeSynonymInstances</b> &lt;#extension-TypeSynonymInstances&gt;</b></dt> 
<dd>Enable type synonyms in instance heads. Implied by <b>FlexibleInstances</b> &lt;#extension-FlexibleInstances&gt;.</dd> 
<dt><b><b>-XUnboxedSums</b> &lt;#extension-UnboxedSums&gt;</b></dt> 
<dd>Enable unboxed sums.</dd> 
<dt><b><b>-XUnboxedTuples</b> &lt;#extension-UnboxedTuples&gt;</b></dt> 
<dd>Enable the use of unboxed tuple syntax.</dd> 
<dt><b><b>-XUndecidableInstances</b> &lt;#extension-UndecidableInstances&gt;</b></dt> 
<dd>Enable undecidable instances.</dd> 
<dt><b><b>-XUndecidableSuperClasses</b> &lt;#extension-UndecidableSuperClasses&gt;</b></dt> 
<dd>Allow all superclass constraints, including those that may result in non-termination of the typechecker.</dd> 
<dt><b><b>-XUnicodeSyntax</b> &lt;#extension-UnicodeSyntax&gt;</b></dt> 
<dd>Enable unicode syntax.</dd> 
<dt><b><b>-XUnliftedDatatypes</b> &lt;#extension-UnliftedDatatypes&gt;</b></dt> 
<dd>Enable unlifted data types.</dd> 
<dt><b><b>-XUnliftedFFITypes</b> &lt;#extension-UnliftedFFITypes&gt;</b></dt> 
<dd>Enable unlifted FFI types</dd> 
<dt><b><b>-XUnliftedNewtypes</b> &lt;#extension-UnliftedNewtypes&gt;</b></dt> 
<dd>Enable unlifted newtypes.</dd> 
<dt><b><b>-XUnsafe</b> &lt;#extension-Unsafe&gt;</b></dt> 
<dd>Enable Safe Haskell &lt;#safe-haskell&gt; Unsafe mode.</dd> 
<dt><b><b>-XViewPatterns</b> &lt;#extension-ViewPatterns&gt;</b></dt> 
<dd>Enable view patterns.</dd>
</dl><h3>Linking options</h3> <dl> 
<dt><b><b>-c</b> &lt;#ghc-flag-c&gt;</b></dt> 
<dd>Stop after generating object (<b>.o</b>) file</dd> 
<dt><b><b>-debug</b> &lt;#ghc-flag-debug&gt;</b></dt> 
<dd>Use the debugging runtime</dd> 
<dt><b><b>-dylib-install-name ⟨path⟩</b> &lt;#ghc-flag-dylib-install-name-path&gt;</b></dt> 
<dd>Set the install name (via <b>-install_name</b> passed to Apple's linker), specifying the full install path of the library file. Any libraries or executables that link with it later will pick up that path as their runtime search location for it. (Darwin/OS X only)</dd> 
<dt><b><b>-dynamic</b> &lt;#ghc-flag-dynamic&gt;</b></dt> 
<dd>Build dynamically-linked object files and executables</dd> 
<dt><b><b>-dynload</b> &lt;#ghc-flag-dynload&gt;</b></dt> 
<dd>Selects one of a number of modes for finding shared libraries at runtime.</dd> 
<dt><b><b>-eventlog</b> &lt;#ghc-flag-eventlog&gt;</b></dt> 
<dd>Enable runtime event tracing</dd> 
<dt><b><b>-fcompact-unwind</b> &lt;#ghc-flag-fcompact-unwind&gt;</b></dt> 
<dd>Instruct the linker to produce a <i>__compact_unwind</i> section.</dd> 
<dt><b><b>-fkeep-cafs</b> &lt;#ghc-flag-fkeep-cafs&gt;</b></dt> 
<dd>Do not garbage-collect CAFs (top-level expressions) at runtime</dd> 
<dt><b><b>-flink-rts</b> &lt;#ghc-flag-flink-rts&gt;</b></dt> 
<dd>Link the runtime when generating a shared or static library</dd> 
<dt><b><b>-fno-embed-manifest</b> &lt;#ghc-flag-fno-embed-manifest&gt;</b></dt> 
<dd>Do not embed the manifest in the executable (Windows only)</dd> 
<dt><b><b>-fno-gen-manifest</b> &lt;#ghc-flag-fno-gen-manifest&gt;</b></dt> 
<dd>Do not generate a manifest file (Windows only)</dd> 
<dt><b><b>-fno-shared-implib</b> &lt;#ghc-flag-fno-shared-implib&gt;</b></dt> 
<dd>Don't generate an import library for a DLL (Windows only)</dd> 
<dt><b><b>-framework ⟨name⟩</b> &lt;#ghc-flag-framework-name&gt;</b></dt> 
<dd>On Darwin/OS X/iOS only, link in the framework ⟨name⟩. This option corresponds to the <b>-framework</b> option for Apple's Linker.</dd> 
<dt><b><b>-framework-path ⟨dir⟩</b> &lt;#ghc-flag-framework-path-dir&gt;</b></dt> 
<dd>On Darwin/OS X/iOS only, add ⟨dir⟩ to the list of directories searched for frameworks. This option corresponds to the <b>-F</b> option for Apple's Linker.</dd> 
<dt><b><b>-fsplit-sections</b> &lt;#ghc-flag-fsplit-sections&gt;</b></dt> 
<dd>Split sections for link-time dead-code stripping</dd> 
<dt><b><b>-fuse-rpaths</b> &lt;#ghc-flag-fuse-rpaths&gt;</b></dt> 
<dd>Set the rpath based on -L flags</dd> 
<dt><b><b>-fwhole-archive-hs-libs</b> &lt;#ghc-flag-fwhole-archive-hs-libs&gt;</b></dt> 
<dd>When linking a binary executable, this inserts the flag <b>-Wl,--whole-archive</b> before any <b>-l</b> flags for Haskell libraries, and <b>-Wl,--no-whole-archive</b> afterwards</dd> 
<dt><b><b>-L ⟨dir⟩</b> &lt;#ghc-flag-L-dir&gt;</b></dt> 
<dd>Add ⟨dir⟩ to the list of directories searched for libraries</dd> 
<dt><b><b>-l ⟨lib⟩</b> &lt;#ghc-flag-l-lib&gt;</b></dt> 
<dd>Link in library ⟨lib⟩</dd> 
<dt><b><b>-main-is ⟨thing⟩</b> &lt;#ghc-flag-main-is-thing&gt;</b></dt> 
<dd>Set main module and function</dd> 
<dt><b><b>-no-hs-main</b> &lt;#ghc-flag-no-hs-main&gt;</b></dt> 
<dd>Don't assume this program contains <b>main</b></dd> 
<dt><b><b>-no-pie</b> &lt;#ghc-flag-no-pie&gt;</b></dt> 
<dd>Don't instruct the linker to produce a position-independent executable.</dd> 
<dt><b><b>-no-rtsopts-suggestions</b> &lt;#ghc-flag-no-rtsopts-suggestions&gt;</b></dt> 
<dd>Don't print RTS suggestions about linking with <b>-rtsopts[=⟨none|some|all|ignore|ignoreAll⟩]</b> &lt;#ghc-flag-rtsopts-none-some-all-ignore-ignoreAll&gt;.</dd> 
<dt><b><b>-package ⟨name⟩</b> &lt;#ghc-flag-package-name&gt;</b></dt> 
<dd>Expose package ⟨pkg⟩</dd> 
<dt><b><b>-pie</b> &lt;#ghc-flag--no-pie&gt;</b></dt> 
<dd>Instruct the linker to produce a position-independent executable.</dd> 
<dt><b><b>-rdynamic</b> &lt;#ghc-flag-rdynamic&gt;</b></dt> 
<dd>This instructs the linker to add all symbols, not only used ones, to the dynamic symbol table. Currently Linux and Windows/MinGW32 only. This is equivalent to using <b>-optl -rdynamic</b> on Linux, and <b>-optl -export-all-symbols</b> on Windows.</dd> 
<dt><b><b>-rtsopts[=⟨none|some|all|ignore|ignoreAll⟩]</b> &lt;#ghc-flag-rtsopts-none-some-all-ignore-ignoreAll&gt;</b></dt> 
<dd>Control whether the RTS behaviour can be tweaked via command-line flags and the <b>GHCRTS</b> environment variable. Using <b>none</b> means no RTS flags can be given; <b>some</b> means only a minimum of safe options can be given (the default); <b>all</b> (or no argument at all) means that all RTS flags are permitted; <b>ignore</b> means RTS flags can be given, but are treated as regular arguments and passed to the Haskell program as arguments; <b>ignoreAll</b> is the same as <b>ignore</b>, but <b>GHCRTS</b> is also ignored. <b>-rtsopts</b> does not affect <b>-with-rtsopts</b> behavior; flags passed via <b>-with-rtsopts</b> are used regardless of <b>-rtsopts</b>.</dd> 
<dt><b><b>-shared</b> &lt;#ghc-flag-shared&gt;</b></dt> 
<dd>Generate a shared library (as opposed to an executable)</dd> 
<dt><b><b>-single-threaded</b> &lt;#ghc-flag-single-threaded&gt;</b></dt> 
<dd>Use the single-threaded runtime</dd> 
<dt><b><b>-static</b> &lt;#ghc-flag-static&gt;</b></dt> 
<dd>Use static Haskell libraries</dd> 
<dt><b><b>-staticlib</b> &lt;#ghc-flag-staticlib&gt;</b></dt> 
<dd>Generate a standalone static library (as opposed to an executable). This is useful when cross compiling. The library together with all its dependencies ends up in in a single static library that can be linked against.</dd> 
<dt><b><b>-threaded</b> &lt;#ghc-flag--single-threaded&gt;</b></dt> 
<dd>Use the threaded runtime</dd> 
<dt><b><b>-with-rtsopts=⟨opts⟩</b> &lt;#ghc-flag-with-rtsopts-opts&gt;</b></dt> 
<dd>Set the default RTS options to ⟨opts⟩.</dd>
</dl><h3>Miscellaneous options</h3> <dl> 
<dt><b><b>-ddump-mod-cycles</b> &lt;#ghc-flag-ddump-mod-cycles&gt;</b></dt> 
<dd>Dump module cycles</dd> 
<dt><b><b>-fdefer-out-of-scope-variables</b> &lt;#ghc-flag-fdefer-out-of-scope-variables&gt;</b></dt> 
<dd>Convert variable out of scope variables errors into warnings. Implied by <b>-fdefer-type-errors</b> &lt;#ghc-flag-fdefer-type-errors&gt;. See also <b>-Wdeferred-out-of-scope-variables</b> &lt;#ghc-flag-Wdeferred-out-of-scope-variables&gt;.</dd> 
<dt><b><b>-fdefer-type-errors</b> &lt;#ghc-flag-fdefer-type-errors&gt;</b></dt> 
<dd>Turn type errors into warnings, deferring the error until runtime &lt;#defer-type-errors&gt;. Implies <b>-fdefer-typed-holes</b> &lt;#ghc-flag-fdefer-typed-holes&gt; and <b>-fdefer-out-of-scope-variables</b> &lt;#ghc-flag-fdefer-out-of-scope-variables&gt;. See also <b>-Wdeferred-type-errors</b> &lt;#ghc-flag-Wdeferred-type-errors&gt;.</dd> 
<dt><b><b>-fdefer-typed-holes</b> &lt;#ghc-flag-fdefer-typed-holes&gt;</b></dt> 
<dd>Convert typed hole &lt;#typed-holes&gt; errors into warnings, deferring the error until runtime &lt;#defer-type-errors&gt;. Implied by <b>-fdefer-type-errors</b> &lt;#ghc-flag-fdefer-type-errors&gt;. See also <b>-Wtyped-holes</b> &lt;#ghc-flag-Wtyped-holes&gt;.</dd> 
<dt><b><b>-fexternal-interpreter</b> &lt;#ghc-flag-fexternal-interpreter&gt;</b></dt> 
<dd>Run interpreted code in a separate process</dd> 
<dt><b><b>-ffamily-application-cache</b> &lt;#ghc-flag-ffamily-application-cache&gt;</b></dt> 
<dd>Use a cache when reducing type family applications</dd> 
<dt><b><b>-fglasgow-exts</b> &lt;#ghc-flag-fglasgow-exts&gt;</b></dt> 
<dd>Deprecated. Enable most language extensions; see Controlling editions and extensions &lt;#options-language&gt; for exactly which ones.</dd> 
<dt><b><b>-fno-safe-haskell</b> &lt;#ghc-flag-fno-safe-haskell&gt;</b></dt> 
<dd>Disable Safe Haskell &lt;#safe-haskell&gt;</dd> 
<dt><b><b>-ghcversion-file ⟨path to ghcversion.h⟩</b> &lt;#ghc-flag-ghcversion-file-path-to-ghcversion.h&gt;</b></dt> 
<dd>(GHC as a C compiler only) Use this <b>ghcversion.h</b> file</dd> 
<dt><b><b>-H ⟨size⟩</b> &lt;#ghc-flag-H-size&gt;</b></dt> 
<dd>Set the minimum size of the heap to ⟨size⟩</dd> 
<dt><b><b>-hidden-module ⟨module name⟩</b> &lt;#ghc-flag-hidden-module-module-name&gt;</b></dt> 
<dd>A module which should not be visible outside its unit.</dd> 
<dt><b><b>-j[⟨n⟩]</b> &lt;#ghc-flag-j-n&gt;</b></dt> 
<dd>When compiling with <b>--make</b> &lt;#ghc-flag-make&gt;, compile ⟨n⟩ modules in parallel.</dd> 
<dt><b><b>-jsem</b> &lt;#ghc-flag-jsem&gt;</b></dt> 
<dd>When compiling with <b>--make</b> &lt;#ghc-flag-make&gt;, coordinate with other processes through the semaphore ⟨sem⟩ to compile modules in parallel.</dd> 
<dt><b><b>-reexported-module ⟨module name⟩</b> &lt;#ghc-flag-reexported-module-module-name&gt;</b></dt> 
<dd>A module which should be reexported from this unit.</dd> 
<dt><b><b>-this-package-name ⟨unit-id⟩</b> &lt;#ghc-flag-this-package-name-unit-id&gt;</b></dt> 
<dd>The name of the package which this module would be part of when installed.</dd> 
<dt><b><b>-unit @⟨filename⟩</b> &lt;#ghc-flag-unit-filename&gt;</b></dt> 
<dd>Specify the options to build a specific unit.</dd> 
<dt><b><b>-working-dir ⟨dir⟩</b> &lt;#ghc-flag-working-dir-dir&gt;</b></dt> 
<dd>Specify the directory a unit is expected to be compiled in.</dd>
</dl><h3>Modes of operation</h3> <dl> 
<dt><b><b>--frontend ⟨module⟩</b> &lt;#ghc-flag-frontend-module&gt;</b></dt> 
<dd>run GHC with the given frontend plugin; see Frontend plugins &lt;#frontend-plugins&gt; for details.</dd> 
<dt><b><b>--help</b> &lt;#ghc-flag-help&gt;</b></dt> 
<dd>Display help</dd> 
<dt><b><b>--info</b> &lt;#ghc-flag-info&gt;</b></dt> 
<dd>display information about the compiler</dd> 
<dt><b><b>--interactive</b> &lt;#ghc-flag-interactive&gt;</b></dt> 
<dd>Interactive mode - normally used by just running <b>ghci</b>; see Using GHCi &lt;#ghci&gt; for details.</dd> 
<dt><b><b>--make</b> &lt;#ghc-flag-make&gt;</b></dt> 
<dd>Build a multi-module Haskell program, automatically figuring out dependencies. Likely to be much easier, and faster, than using <b>make</b>; see Using ghc --make &lt;#make-mode&gt; for details.</dd> 
<dt><b><b>--numeric-version</b> &lt;#ghc-flag-numeric-version&gt;</b></dt> 
<dd>display GHC version (numeric only)</dd> 
<dt><b><b>--print-booter-version</b> &lt;#ghc-flag-print-booter-version&gt;</b></dt> 
<dd>display bootstrap compiler version</dd> 
<dt><b><b>--print-build-platform</b> &lt;#ghc-flag-print-build-platform&gt;</b></dt> 
<dd>display platform on which GHC was built</dd> 
<dt><b><b>--print-c-compiler-flags</b> &lt;#ghc-flag-print-c-compiler-flags&gt;</b></dt> 
<dd>C compiler flags used to build GHC</dd> 
<dt><b><b>--print-c-compiler-link-flags</b> &lt;#ghc-flag-print-c-compiler-link-flags&gt;</b></dt> 
<dd>C linker flags used to build GHC</dd> 
<dt><b><b>--print-debug-on</b> &lt;#ghc-flag-print-debug-on&gt;</b></dt> 
<dd>print whether GHC was built with <b>-DDEBUG</b></dd> 
<dt><b><b>--print-global-package-db</b> &lt;#ghc-flag-print-global-package-db&gt;</b></dt> 
<dd>display GHC's global package database directory</dd> 
<dt><b><b>--print-have-interpreter</b> &lt;#ghc-flag-print-have-interpreter&gt;</b></dt> 
<dd>display whether GHC was built with interactive support</dd> 
<dt><b><b>--print-have-native-code-generator</b> &lt;#ghc-flag-print-have-native-code-generator&gt;</b></dt> 
<dd>display whether target platform has NCG support</dd> 
<dt><b><b>--print-host-platform</b> &lt;#ghc-flag-print-host-platform&gt;</b></dt> 
<dd>display host platform of GHC</dd> 
<dt><b><b>--print-ld-flags</b> &lt;#ghc-flag-print-ld-flags&gt;</b></dt> 
<dd>display linker flags used to compile GHC</dd> 
<dt><b><b>--print-leading-underscore</b> &lt;#ghc-flag-print-leading-underscore&gt;</b></dt> 
<dd>display use of leading underscores on symbol names</dd> 
<dt><b><b>--print-libdir</b> &lt;#ghc-flag-print-libdir&gt;</b></dt> 
<dd>display GHC library directory</dd> 
<dt><b><b>--print-object-splitting-supported</b> &lt;#ghc-flag-print-object-splitting-supported&gt;</b></dt> 
<dd>display whether GHC supports object splitting</dd> 
<dt><b><b>--print-project-git-commit-id</b> &lt;#ghc-flag-print-project-git-commit-id&gt;</b></dt> 
<dd>display Git commit id GHC is built from</dd> 
<dt><b><b>--print-project-version</b> &lt;#ghc-flag-print-project-version&gt;</b></dt> 
<dd>display GHC version</dd> 
<dt><b><b>--print-rts-ways</b> &lt;#ghc-flag-print-rts-ways&gt;</b></dt> 
<dd>display which way RTS was built</dd> 
<dt><b><b>--print-stage</b> &lt;#ghc-flag-print-stage&gt;</b></dt> 
<dd>display <b>stage</b> number of GHC</dd> 
<dt><b><b>--print-support-smp</b> &lt;#ghc-flag-print-support-smp&gt;</b></dt> 
<dd>display whether GHC was compiled with SMP support</dd> 
<dt><b><b>--print-tables-next-to-code</b> &lt;#ghc-flag-print-tables-next-to-code&gt;</b></dt> 
<dd>display whether GHC was compiled with <b>--enable-tables-next-to-code</b></dd> 
<dt><b><b>--print-target-platform</b> &lt;#ghc-flag-print-target-platform&gt;</b></dt> 
<dd>display target platform of GHC</dd> 
<dt><b><b>--print-unregisterised</b> &lt;#ghc-flag-print-unregisterised&gt;</b></dt> 
<dd>display whether this GHC was built in unregisterised mode</dd> 
<dt><b><b>--run ⟨file⟩</b> &lt;#ghc-flag-run-file&gt;</b></dt> 
<dd>Run a Haskell program.</dd> 
<dt><b><b>--show-iface ⟨file⟩</b> &lt;#ghc-flag-show-iface-file&gt;</b></dt> 
<dd>display the contents of an interface file.</dd> 
<dt><b><b>--show-options</b> &lt;#ghc-flag-show-options&gt;</b></dt> 
<dd>display the supported command line options</dd> 
<dt><b><b>--supported-extensions</b> &lt;#ghc-flag-supported-extensions&gt;</b></dt> 
<dd>display the supported language extensions</dd> 
<dt><b><b>--version</b> &lt;#ghc-flag-version&gt;</b></dt> 
<dd>display GHC version</dd> 
<dt><b><b>-e ⟨expr⟩</b> &lt;#ghc-flag-e-expr&gt;</b></dt> 
<dd>Evaluate <b>expr</b>; see Expression evaluation mode &lt;#eval-mode&gt; for details.</dd> 
<dt><b><b>-M</b> &lt;#ghc-flag-M&gt;</b></dt> 
<dd>generate dependency information suitable for use in a <b>Makefile</b>; see Dependency generation &lt;#makefile-dependencies&gt; for details.</dd> 
<dt><b><b>-shared</b> &lt;#ghc-flag-shared&gt;</b></dt> 
<dd>Create a shared object.</dd>
</dl><h3>Individual optimizations</h3> <dl> 
<dt><b><b>-fasm-shortcutting</b> &lt;#ghc-flag-fasm-shortcutting&gt;</b></dt> 
<dd>Enable shortcutting on assembly. Implied by <b>-O2</b> &lt;#ghc-flag-O2&gt;.</dd> 
<dt><b><b>-fbinary-blob-threshold=⟨n⟩</b> &lt;#ghc-flag-fbinary-blob-threshold-n&gt;</b></dt> 
<dd><i>default: 500K.</i> Tweak assembly generator for binary blobs.</dd> 
<dt><b><b>-fblock-layout-cfg</b> &lt;#ghc-flag-fblock-layout-cfg&gt;</b></dt> 
<dd>Use the new cfg based block layout algorithm. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fblock-layout-weightless</b> &lt;#ghc-flag-fblock-layout-weightless&gt;</b></dt> 
<dd>Ignore cfg weights for code layout.</dd> 
<dt><b><b>-fblock-layout-weights</b> &lt;#ghc-flag-fblock-layout-weights&gt;</b></dt> 
<dd>Sets edge weights used by the new code layout algorithm.</dd> 
<dt><b><b>-fcall-arity</b> &lt;#ghc-flag-fcall-arity&gt;</b></dt> 
<dd>Enable call-arity optimisation. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcase-folding</b> &lt;#ghc-flag-fcase-folding&gt;</b></dt> 
<dd>Enable constant folding in case expressions. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcase-merge</b> &lt;#ghc-flag-fcase-merge&gt;</b></dt> 
<dd>Enable case-merging. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcmm-control-flow</b> &lt;#ghc-flag-fcmm-control-flow&gt;</b></dt> 
<dd>Enable control flow optimisation in the Cmm backend. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcmm-elim-common-blocks</b> &lt;#ghc-flag-fcmm-elim-common-blocks&gt;</b></dt> 
<dd>Enable Cmm common block elimination. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcmm-sink</b> &lt;#ghc-flag-fcmm-sink&gt;</b></dt> 
<dd>Enable Cmm sinking. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcmm-static-pred</b> &lt;#ghc-flag-fcmm-static-pred&gt;</b></dt> 
<dd>Enable static control flow prediction. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcore-constant-folding</b> &lt;#ghc-flag-fcore-constant-folding&gt;</b></dt> 
<dd>Enable constant folding in Core. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcpr-anal</b> &lt;#ghc-flag-fcpr-anal&gt;</b></dt> 
<dd>Turn on Constructed Product Result analysis. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcross-module-specialise</b> &lt;#ghc-flag-fcross-module-specialise&gt;</b></dt> 
<dd>Turn on specialisation of overloaded functions imported from other modules. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fcse</b> &lt;#ghc-flag-fcse&gt;</b></dt> 
<dd>Enable common sub-expression elimination. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fdicts-cheap</b> &lt;#ghc-flag-fdicts-cheap&gt;</b></dt> 
<dd>Make dictionary-valued expressions seem cheap to the optimiser.</dd> 
<dt><b><b>-fdicts-strict</b> &lt;#ghc-flag-fdicts-strict&gt;</b></dt> 
<dd>Make dictionaries strict. Implied by <b>-O2</b> &lt;#ghc-flag-O2&gt;.</dd> 
<dt><b><b>-fdmd-tx-dict-sel</b> &lt;#ghc-flag-fdmd-tx-dict-sel&gt;</b></dt> 
<dd><i>(deprecated)</i> Use a special demand transformer for dictionary selectors.</dd> 
<dt><b><b>-fdmd-unbox-width=⟨n⟩</b> &lt;#ghc-flag-fdmd-unbox-width-n&gt;</b></dt> 
<dd><i>default: 3.</i> Boxity analysis pretends that returned records with this many fields can be unboxed.</dd> 
<dt><b><b>-fdo-clever-arg-eta-expansion</b> &lt;#ghc-flag-fdo-clever-arg-eta-expansion&gt;</b></dt> 
<dd>Enable sophisticated argument eta-expansion. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fdo-eta-reduction</b> &lt;#ghc-flag-fdo-eta-reduction&gt;</b></dt> 
<dd>Enable eta-reduction. Always enabled by default.</dd> 
<dt><b><b>-fdo-lambda-eta-expansion</b> &lt;#ghc-flag-fdo-lambda-eta-expansion&gt;</b></dt> 
<dd>Enable lambda eta-expansion. Always enabled by default.</dd> 
<dt><b><b>-feager-blackholing</b> &lt;#ghc-flag-feager-blackholing&gt;</b></dt> 
<dd>Turn on eager blackholing &lt;#parallel-compile-options&gt;</dd> 
<dt><b><b>-fenable-rewrite-rules</b> &lt;#ghc-flag-fenable-rewrite-rules&gt;</b></dt> 
<dd>Switch on all rewrite rules (including rules generated by automatic specialisation of overloaded functions). Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fexcess-precision</b> &lt;#ghc-flag-fexcess-precision&gt;</b></dt> 
<dd>Enable excess intermediate precision</dd> 
<dt><b><b>-fexitification</b> &lt;#ghc-flag-fexitification&gt;</b></dt> 
<dd>Enables exitification optimisation. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fexpose-all-unfoldings</b> &lt;#ghc-flag-fexpose-all-unfoldings&gt;</b></dt> 
<dd>Expose all unfoldings, even for very large or recursive functions.</dd> 
<dt><b><b>-ffloat-in</b> &lt;#ghc-flag-ffloat-in&gt;</b></dt> 
<dd>Turn on the float-in transformation. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-ffull-laziness</b> &lt;#ghc-flag-ffull-laziness&gt;</b></dt> 
<dd>Turn on full laziness (floating bindings outwards). Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-ffun-to-thunk</b> &lt;#ghc-flag-ffun-to-thunk&gt;</b></dt> 
<dd><i>(deprecated)</i> superseded by -ffull-laziness.</dd> 
<dt><b><b>-fignore-asserts</b> &lt;#ghc-flag-fignore-asserts&gt;</b></dt> 
<dd>Ignore assertions in the source. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fignore-interface-pragmas</b> &lt;#ghc-flag-fignore-interface-pragmas&gt;</b></dt> 
<dd>Ignore pragmas in interface files. Implied by <b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt; only.</dd> 
<dt><b><b>-finline-generics</b> &lt;#ghc-flag-finline-generics&gt;</b></dt> 
<dd>Annotate methods of derived Generic and Generic1 instances with INLINE[1] pragmas based on heuristics. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-finline-generics-aggressively</b> &lt;#ghc-flag-finline-generics-aggressively&gt;</b></dt> 
<dd>Annotate methods of all derived Generic and Generic1 instances with INLINE[1] pragmas.</dd> 
<dt><b><b>-finter-module-far-jumps</b> &lt;#ghc-flag-finter-module-far-jumps&gt;</b></dt> 
<dd>Assume code sections can be very large.</dd> 
<dt><b><b>-fkeep-auto-rules</b> &lt;#ghc-flag-fkeep-auto-rules&gt;</b></dt> 
<dd>Keep all &quot;auto&quot; rules, generated by specialisation</dd> 
<dt><b><b>-flate-dmd-anal</b> &lt;#ghc-flag-flate-dmd-anal&gt;</b></dt> 
<dd>Run demand analysis again, at the end of the simplification pipeline</dd> 
<dt><b><b>-flate-specialise</b> &lt;#ghc-flag-flate-specialise&gt;</b></dt> 
<dd>Run a late specialisation pass</dd> 
<dt><b><b>-fliberate-case</b> &lt;#ghc-flag-fliberate-case&gt;</b></dt> 
<dd>Turn on the liberate-case transformation. Implied by <b>-O2</b> &lt;#ghc-flag-O2&gt;.</dd> 
<dt><b><b>-fliberate-case-threshold=⟨n⟩</b> &lt;#ghc-flag-fliberate-case-threshold-n&gt;</b></dt> 
<dd><i>default: 2000.</i> Set the size threshold for the liberate-case transformation to ⟨n⟩</dd> 
<dt><b><b>-fllvm-pass-vectors-in-regs</b> &lt;#ghc-flag-fllvm-pass-vectors-in-regs&gt;</b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-flocal-float-out</b> &lt;#ghc-flag-flocal-float-out&gt;</b></dt> 
<dd>Enable local floating definitions out of let-binds.</dd> 
<dt><b><b>-flocal-float-out-top-level</b> &lt;#ghc-flag-flocal-float-out-top-level&gt;</b></dt> 
<dd>Enable local floating to float top-level bindings</dd> 
<dt><b><b>-floopification</b> &lt;#ghc-flag-floopification&gt;</b></dt> 
<dd>Turn saturated self-recursive tail-calls into local jumps in the generated assembly. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fmax-forced-spec-args=⟨n⟩</b> &lt;#ghc-flag-fmax-forced-spec-args-n&gt;</b></dt> 
<dd><i>default: 333.</i> Maximum number of value arguments for forced SpecConstr specializations.</dd> 
<dt><b><b>-fmax-inline-alloc-size=⟨n⟩</b> &lt;#ghc-flag-fmax-inline-alloc-size-n&gt;</b></dt> 
<dd><i>default: 128.</i> Set the maximum size of inline array allocations to ⟨n⟩ bytes (default: 128).</dd> 
<dt><b><b>-fmax-inline-memcpy-insns=⟨n⟩</b> &lt;#ghc-flag-fmax-inline-memcpy-insns-n&gt;</b></dt> 
<dd><i>default: 32.</i> Inline <b>memcpy</b> calls if they would generate no more than ⟨n⟩ pseudo instructions.</dd> 
<dt><b><b>-fmax-inline-memset-insns=⟨n⟩</b> &lt;#ghc-flag-fmax-inline-memset-insns-n&gt;</b></dt> 
<dd><i>default: 32.</i> Inline <b>memset</b> calls if they would generate no more than ⟨n⟩ pseudo instructions</dd> 
<dt><b><b>-fmax-simplifier-iterations=⟨n⟩</b> &lt;#ghc-flag-fmax-simplifier-iterations-n&gt;</b></dt> 
<dd><i>default: 4.</i> Set the max iterations for the simplifier.</dd> 
<dt><b><b>-fmax-uncovered-patterns=⟨n⟩</b> &lt;#ghc-flag-fmax-uncovered-patterns-n&gt;</b></dt> 
<dd><i>default: 4.</i> Set the maximum number of patterns to display in warnings about non-exhaustive ones.</dd> 
<dt><b><b>-fmax-worker-args=⟨n⟩</b> &lt;#ghc-flag-fmax-worker-args-n&gt;</b></dt> 
<dd><i>default: 10.</i> Maximum number of value arguments for a worker.</dd> 
<dt><b><b>-fno-opt-coercion</b> &lt;#ghc-flag-fno-opt-coercion&gt;</b></dt> 
<dd>Turn off the coercion optimiser</dd> 
<dt><b><b>-fno-pre-inlining</b> &lt;#ghc-flag-fno-pre-inlining&gt;</b></dt> 
<dd>Turn off pre-inlining</dd> 
<dt><b><b>-fno-state-hack</b> &lt;#ghc-flag-fno-state-hack&gt;</b></dt> 
<dd>Turn off the state hackwhereby any lambda with a real-world state token as argument is considered to be single-entry. Hence OK to inline things inside it.</dd> 
<dt><b><b>-fomit-interface-pragmas</b> &lt;#ghc-flag-fomit-interface-pragmas&gt;</b></dt> 
<dd>Don't generate interface pragmas. Implied by <b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt; only.</dd> 
<dt><b><b>-fomit-yields</b> &lt;#ghc-flag-fomit-yields&gt;</b></dt> 
<dd>Omit heap checks when no allocation is being performed.</dd> 
<dt><b><b>-foptimal-applicative-do</b> &lt;#ghc-flag-foptimal-applicative-do&gt;</b></dt> 
<dd>Use a slower but better algorithm for ApplicativeDo</dd> 
<dt><b><b>-fpedantic-bottoms</b> &lt;#ghc-flag-fpedantic-bottoms&gt;</b></dt> 
<dd>Make GHC be more precise about its treatment of bottom (but see also <b>-fno-state-hack</b> &lt;#ghc-flag-fno-state-hack&gt;). In particular, GHC will not eta-expand through a case expression.</dd> 
<dt><b><b>-fpolymorphic-specialisation</b> &lt;#ghc-flag-fpolymorphic-specialisation&gt;</b></dt> 
<dd>Allow specialisation to abstract over free type variables</dd> 
<dt><b><b>-fregs-graph</b> &lt;#ghc-flag-fregs-graph&gt;</b></dt> 
<dd>Use the graph colouring register allocator for register allocation in the native code generator.</dd> 
<dt><b><b>-fregs-iterative</b> &lt;#ghc-flag-fregs-iterative&gt;</b></dt> 
<dd>Use the iterative coalescing graph colouring register allocator in the native code generator.</dd> 
<dt><b><b>-fsimpl-tick-factor=⟨n⟩</b> &lt;#ghc-flag-fsimpl-tick-factor-n&gt;</b></dt> 
<dd><i>default: 100.</i> Set the percentage factor for simplifier ticks.</dd> 
<dt><b><b>-fsimplifier-phases=⟨n⟩</b> &lt;#ghc-flag-fsimplifier-phases-n&gt;</b></dt> 
<dd><i>default: 2.</i> Set the number of phases for the simplifier. Ignored with <b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt;.</dd> 
<dt><b><b>-fsolve-constant-dicts</b> &lt;#ghc-flag-fsolve-constant-dicts&gt;</b></dt> 
<dd>When solving constraints, try to eagerly solve super classes using available dictionaries. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fspec-constr</b> &lt;#ghc-flag-fspec-constr&gt;</b></dt> 
<dd>Turn on the SpecConstr transformation. Implied by <b>-O2</b> &lt;#ghc-flag-O2&gt;.</dd> 
<dt><b><b>-fspec-constr-count=⟨n⟩</b> &lt;#ghc-flag-fspec-constr-count-n&gt;</b></dt> 
<dd>default: 3.* Set to ⟨n⟩ the maximum number of specialisations that will be created for any one function by the SpecConstr transformation.</dd> 
<dt><b><b>-fspec-constr-keen</b> &lt;#ghc-flag-fspec-constr-keen&gt;</b></dt> 
<dd>Specialize a call with an explicit constructor argument, even if the argument is not scrutinised in the body of the function</dd> 
<dt><b><b>-fspec-constr-threshold=⟨n⟩</b> &lt;#ghc-flag-fspec-constr-threshold-n&gt;</b></dt> 
<dd><i>default: 2000.</i> Set the size threshold for the SpecConstr transformation to ⟨n⟩.</dd> 
<dt><b><b>-fspec-eval</b> &lt;#ghc-flag-fspec-eval&gt;</b></dt> 
<dd>Enables speculative evaluation.</dd> 
<dt><b><b>-fspec-eval-dictfun</b> &lt;#ghc-flag-fspec-eval-dictfun&gt;</b></dt> 
<dd>Enables speculative evaluation of dictionary functions.</dd> 
<dt><b><b>-fspecialise</b> &lt;#ghc-flag-fspecialise&gt;</b></dt> 
<dd>Turn on specialisation of overloaded functions. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fspecialise-aggressively</b> &lt;#ghc-flag-fspecialise-aggressively&gt;</b></dt> 
<dd>Turn on specialisation of overloaded functions regardless of size, if unfolding is available</dd> 
<dt><b><b>-fspecialise-incoherents</b> &lt;#ghc-flag-fspecialise-incoherents&gt;</b></dt> 
<dd>Enable specialisation on incoherent instances</dd> 
<dt><b><b>-fstatic-argument-transformation</b> &lt;#ghc-flag-fstatic-argument-transformation&gt;</b></dt> 
<dd>Turn on the static argument transformation.</dd> 
<dt><b><b>-fstg-cse</b> &lt;#ghc-flag-fstg-cse&gt;</b></dt> 
<dd>Enable common sub-expression elimination on the STG intermediate language. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-fstg-lift-lams</b> &lt;#ghc-flag-fstg-lift-lams&gt;</b></dt> 
<dd>Enable late lambda lifting on the STG intermediate language. Implied by <b>-O2</b> &lt;#ghc-flag-O2&gt;.</dd> 
<dt><b><b>-fstg-lift-lams-known</b> &lt;#ghc-flag-fstg-lift-lams-known&gt;</b></dt> 
<dd>Allow turning known into unknown calls while performing late lambda lifting.</dd> 
<dt><b><b>-fstg-lift-lams-non-rec-args</b> &lt;#ghc-flag-fstg-lift-lams-non-rec-args&gt;</b></dt> 
<dd>Create top-level non-recursive functions with at most &lt;n&gt; parameters while performing late lambda lifting.</dd> 
<dt><b><b>-fstg-lift-lams-rec-args</b> &lt;#ghc-flag-fstg-lift-lams-rec-args&gt;</b></dt> 
<dd>Create top-level recursive functions with at most &lt;n&gt; parameters while performing late lambda lifting.</dd> 
<dt><b><b>-fstrictness</b> &lt;#ghc-flag-fstrictness&gt;</b></dt> 
<dd>Turn on demand analysis. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;. Implies <b>-fworker-wrapper</b> &lt;#ghc-flag-fworker-wrapper&gt;</dd> 
<dt><b><b>-fstrictness-before=⟨n⟩</b> &lt;#ghc-flag-fstrictness-before-n&gt;</b></dt> 
<dd>Run an additional demand analysis before simplifier phase ⟨n⟩</dd> 
<dt><b><b>-funbox-small-strict-fields</b> &lt;#ghc-flag-funbox-small-strict-fields&gt;</b></dt> 
<dd>Flatten strict constructor fields with a pointer-sized representation. Implied by <b>-O</b> &lt;#ghc-flag-O&gt;.</dd> 
<dt><b><b>-funbox-strict-fields</b> &lt;#ghc-flag-funbox-strict-fields&gt;</b></dt> 
<dd>Flatten strict constructor fields</dd> 
<dt><b><b>-funfolding-case-scaling=⟨n⟩</b> &lt;#ghc-flag-funfolding-case-scaling-n&gt;</b></dt> 
<dd><i>default: 30.</i> Apply a penalty of (inlining_cost * <i>1/n</i>) for each level of case nesting.</dd> 
<dt><b><b>-funfolding-case-threshold=⟨n⟩</b> &lt;#ghc-flag-funfolding-case-threshold-n&gt;</b></dt> 
<dd><i>default: 2.</i> Reduce inlining for cases nested deeper than n.</dd> 
<dt><b><b>-funfolding-creation-threshold=⟨n⟩</b> &lt;#ghc-flag-funfolding-creation-threshold-n&gt;</b></dt> 
<dd><i>default: 750.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-funfolding-dict-discount=⟨n⟩</b> &lt;#ghc-flag-funfolding-dict-discount-n&gt;</b></dt> 
<dd><i>default: 30.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-funfolding-fun-discount=⟨n⟩</b> &lt;#ghc-flag-funfolding-fun-discount-n&gt;</b></dt> 
<dd><i>default: 60.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-funfolding-keeness-factor=⟨n⟩</b> &lt;#ghc-flag-funfolding-keeness-factor-n&gt;</b></dt> 
<dd>This has been deprecated in GHC 9.0.1.</dd> 
<dt><b><b>-funfolding-use-threshold=⟨n⟩</b> &lt;#ghc-flag-funfolding-use-threshold-n&gt;</b></dt> 
<dd><i>default: 80.</i> Tweak unfolding settings.</dd> 
<dt><b><b>-fworker-wrapper</b> &lt;#ghc-flag-fworker-wrapper&gt;</b></dt> 
<dd>Enable the worker/wrapper transformation. Implied by <b>-O</b> &lt;#ghc-flag-O&gt; and by <b>-fstrictness</b> &lt;#ghc-flag-fstrictness&gt;.</dd> 
<dt><b><b>-fworker-wrapper-cbv</b> &lt;#ghc-flag-fworker-wrapper-cbv&gt;</b></dt> 
<dd>Enable w/w splits for wrappers whos sole purpose is evaluating arguments.</dd>
</dl><h3>Optimization levels</h3> <dl> 
<dt><b><b>-O</b> &lt;#ghc-flag-O&gt;</b></dt> 
<dd>Enable level 1 optimisations</dd> 
<dt><b><b>-O0</b> &lt;#ghc-flag--O⟨n⟩&gt;</b></dt> 
<dd>Disable optimisations (default)</dd> 
<dt><b><b>-O2</b> &lt;#ghc-flag-O2&gt;</b></dt> 
<dd>Enable level 2 optimisations</dd> 
<dt><b><b>-O⟨n⟩</b> &lt;#ghc-flag-On&gt;</b></dt> 
<dd>Any -On where n &gt; 2 is the same as -O2.</dd>
</dl><h3>Package options</h3> <dl> 
<dt><b><b>-clear-package-db</b> &lt;#ghc-flag-clear-package-db&gt;</b></dt> 
<dd>Clear the package db stack.</dd> 
<dt><b><b>-distrust ⟨pkg⟩</b> &lt;#ghc-flag-distrust-pkg&gt;</b></dt> 
<dd>Expose package ⟨pkg⟩ and set it to be distrusted. See Safe Haskell &lt;#safe-haskell&gt;.</dd> 
<dt><b><b>-distrust-all-packages</b> &lt;#ghc-flag-distrust-all-packages&gt;</b></dt> 
<dd>Distrust all packages by default. See Safe Haskell &lt;#safe-haskell&gt;.</dd> 
<dt><b><b>-fpackage-trust</b> &lt;#ghc-flag-fpackage-trust&gt;</b></dt> 
<dd>Enable Safe Haskell &lt;#safe-haskell&gt; trusted package requirement for trustworthy modules.</dd> 
<dt><b><b>-global-package-db</b> &lt;#ghc-flag-global-package-db&gt;</b></dt> 
<dd>Add the global package db to the stack.</dd> 
<dt><b><b>-hide-all-packages</b> &lt;#ghc-flag-hide-all-packages&gt;</b></dt> 
<dd>Hide all packages by default</dd> 
<dt><b><b>-hide-package ⟨pkg⟩</b> &lt;#ghc-flag-hide-package-pkg&gt;</b></dt> 
<dd>Hide package ⟨pkg⟩</dd> 
<dt><b><b>-ignore-package ⟨pkg⟩</b> &lt;#ghc-flag-ignore-package-pkg&gt;</b></dt> 
<dd>Ignore package ⟨pkg⟩</dd> 
<dt><b><b>-no-auto-link-packages</b> &lt;#ghc-flag-no-auto-link-packages&gt;</b></dt> 
<dd>Don't automatically link in the base and rts packages.</dd> 
<dt><b><b>-no-global-package-db</b> &lt;#ghc-flag-no-global-package-db&gt;</b></dt> 
<dd>Remove the global package db from the stack.</dd> 
<dt><b><b>-no-user-package-db</b> &lt;#ghc-flag-no-user-package-db&gt;</b></dt> 
<dd>Remove the user's package db from the stack.</dd> 
<dt><b><b>-package ⟨pkg⟩</b> &lt;#ghc-flag-package-pkg&gt;</b></dt> 
<dd>Expose package ⟨pkg⟩</dd> 
<dt><b><b>-package-db ⟨file⟩</b> &lt;#ghc-flag-package-db-file&gt;</b></dt> 
<dd>Add ⟨file⟩ to the package db stack.</dd> 
<dt><b><b>-package-env ⟨file⟩|⟨name⟩</b> &lt;#ghc-flag-package-env-file-name&gt;</b></dt> 
<dd>Use the specified package environment.</dd> 
<dt><b><b>-package-id ⟨unit-id⟩</b> &lt;#ghc-flag-package-id-unit-id&gt;</b></dt> 
<dd>Expose package by id ⟨unit-id⟩</dd> 
<dt><b><b>-this-unit-id ⟨unit-id⟩</b> &lt;#ghc-flag-this-unit-id-unit-id&gt;</b></dt> 
<dd>Compile to be part of unit (i.e. package) ⟨unit-id⟩</dd> 
<dt><b><b>-trust ⟨pkg⟩</b> &lt;#ghc-flag-trust-pkg&gt;</b></dt> 
<dd>Expose package ⟨pkg⟩ and set it to be trusted. See Safe Haskell &lt;#safe-haskell&gt;.</dd> 
<dt><b><b>-user-package-db</b> &lt;#ghc-flag-user-package-db&gt;</b></dt> 
<dd>Add the user's package db to the stack.</dd>
</dl><h3>Phases of compilation</h3> <dl> 
<dt><b><b>--merge-objs</b> &lt;#ghc-flag-merge-objs&gt;</b></dt> 
<dd>Merge a set of objects into a GHCi library.</dd> 
<dt><b><b>-C</b> &lt;#ghc-flag-C&gt;</b></dt> 
<dd>Stop after generating C (<b>.hc</b> file)</dd> 
<dt><b><b>-c</b> &lt;#ghc-flag-c&gt;</b></dt> 
<dd>Stop after generating object (<b>.o</b>) file</dd> 
<dt><b><b>-E</b> &lt;#ghc-flag-E&gt;</b></dt> 
<dd>Stop after preprocessing (<b>.hspp</b> file)</dd> 
<dt><b><b>-F</b> &lt;#ghc-flag-F&gt;</b></dt> 
<dd>Enable the use of a pre-processor &lt;#pre-processor&gt; (set with <b>-pgmF ⟨cmd⟩</b> &lt;#ghc-flag-pgmF-cmd&gt;)</dd> 
<dt><b><b>-S</b> &lt;#ghc-flag-S&gt;</b></dt> 
<dd>Stop after generating assembly (<b>.s</b> file)</dd> 
<dt><b><b>-x ⟨suffix⟩</b> &lt;#ghc-flag-x-suffix&gt;</b></dt> 
<dd>Override default behaviour for source files</dd>
</dl><h3>Overriding external programs</h3> <dl> 
<dt><b><b>-pgma ⟨cmd⟩</b> &lt;#ghc-flag-pgma-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the assembler</dd> 
<dt><b><b>-pgmc ⟨cmd⟩</b> &lt;#ghc-flag-pgmc-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the C compiler</dd> 
<dt><b><b>-pgmCmmP ⟨cmd⟩</b> &lt;#ghc-flag-pgmCmmP-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the C-- C pre-processor</dd> 
<dt><b><b>-pgmcxx ⟨cmd⟩</b> &lt;#ghc-flag-pgmcxx-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the C++ compiler</dd> 
<dt><b><b>-pgmF ⟨cmd⟩</b> &lt;#ghc-flag-pgmF-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the pre-processor (with <b>-F</b> &lt;#ghc-flag-F&gt; only)</dd> 
<dt><b><b>-pgmi ⟨cmd⟩</b> &lt;#ghc-flag-pgmi-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the external interpreter command.</dd> 
<dt><b><b>-pgminstall_name_tool ⟨cmd⟩</b> &lt;#ghc-flag-pgminstall_name_tool-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the program to inject <b>runpath</b> into mach-o dylibs on macOS</dd> 
<dt><b><b>-pgmJSP ⟨cmd⟩</b> &lt;#ghc-flag-pgmJSP-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the JavaScript C pre-processor (only for javascript-backend)</dd> 
<dt><b><b>-pgmL ⟨cmd⟩</b> &lt;#ghc-flag-pgmL-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the literate pre-processor</dd> 
<dt><b><b>-pgml ⟨cmd⟩</b> &lt;#ghc-flag-pgml-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the linker</dd> 
<dt><b><b>-pgmlas ⟨cmd⟩</b> &lt;#ghc-flag-pgmlas-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the LLVM assembler</dd> 
<dt><b><b>-pgmlc ⟨cmd⟩</b> &lt;#ghc-flag-pgmlc-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the LLVM compiler</dd> 
<dt><b><b>-pgmlm ⟨cmd⟩</b> &lt;#ghc-flag-pgmlm-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the linker when merging object files</dd> 
<dt><b><b>-pgmlo ⟨cmd⟩</b> &lt;#ghc-flag-pgmlo-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the LLVM optimiser</dd> 
<dt><b><b>-pgmotool ⟨cmd⟩</b> &lt;#ghc-flag-pgmotool-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the program to inspect mach-o dylibs on macOS</dd> 
<dt><b><b>-pgmP ⟨cmd⟩</b> &lt;#ghc-flag-pgmP-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the C pre-processor (with <b>-cpp</b> &lt;#ghc-flag-cpp&gt; only)</dd> 
<dt><b><b>-pgms ⟨cmd⟩</b> &lt;#ghc-flag-pgms-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the splitter</dd> 
<dt><b><b>-pgmwindres ⟨cmd⟩</b> &lt;#ghc-flag-pgmwindres-cmd&gt;</b></dt> 
<dd>Use ⟨cmd⟩ as the program for embedding manifests on Windows.</dd>
</dl><h3>Phase-specific options</h3> <dl> 
<dt><b><b>-opta ⟨option⟩</b> &lt;#ghc-flag-opta-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the assembler</dd> 
<dt><b><b>-optc ⟨option⟩</b> &lt;#ghc-flag-optc-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the C compiler</dd> 
<dt><b><b>-optCmmP ⟨option⟩</b> &lt;#ghc-flag-optCmmP-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the C-- C pre-processor.</dd> 
<dt><b><b>-optcxx ⟨option⟩</b> &lt;#ghc-flag-optcxx-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the C++ compiler</dd> 
<dt><b><b>-optF ⟨option⟩</b> &lt;#ghc-flag-optF-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the custom pre-processor</dd> 
<dt><b><b>-opti ⟨option⟩</b> &lt;#ghc-flag-opti-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the interpreter sub-process.</dd> 
<dt><b><b>-optJSP ⟨option⟩</b> &lt;#ghc-flag-optJSP-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to JavaScript C pre-processor (only for javascript-backend)</dd> 
<dt><b><b>-optL ⟨option⟩</b> &lt;#ghc-flag-optL-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the literate pre-processor</dd> 
<dt><b><b>-optl ⟨option⟩</b> &lt;#ghc-flag-optl-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the linker</dd> 
<dt><b><b>-optlas ⟨option⟩</b> &lt;#ghc-flag-optlas-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the LLVM assembler</dd> 
<dt><b><b>-optlc ⟨option⟩</b> &lt;#ghc-flag-optlc-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the LLVM compiler</dd> 
<dt><b><b>-optlm ⟨option⟩</b> &lt;#ghc-flag-optlm-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the linker when merging object files.</dd> 
<dt><b><b>-optlo ⟨option⟩</b> &lt;#ghc-flag-optlo-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to the LLVM optimiser</dd> 
<dt><b><b>-optP ⟨option⟩</b> &lt;#ghc-flag-optP-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to cpp (with <b>-cpp</b> &lt;#ghc-flag-cpp&gt; only)</dd> 
<dt><b><b>-optwindres ⟨option⟩</b> &lt;#ghc-flag-optwindres-option&gt;</b></dt> 
<dd>pass ⟨option⟩ to <b>windres</b>.</dd> 
<dt><b><b>-pgmc-supports-no-pie</b> &lt;#ghc-flag-pgmc-supports-no-pie&gt;</b></dt> 
<dd><i>(deprecated)</i> Indicate that the linker supports <b>-no-pie</b></dd> 
<dt><b><b>-pgml-supports-no-pie</b> &lt;#ghc-flag-pgml-supports-no-pie&gt;</b></dt> 
<dd>Indicate that the linker supports <b>-no-pie</b></dd>
</dl><h3>Platform-specific options</h3> <dl> 
<dt><b><b>-mavx</b> &lt;#ghc-flag-mavx&gt;</b></dt> 
<dd>(x86 only) Enable support for AVX SIMD extensions</dd> 
<dt><b><b>-mavx2</b> &lt;#ghc-flag-mavx2&gt;</b></dt> 
<dd>(x86 only) Enable support for AVX2 SIMD extensions</dd> 
<dt><b><b>-mavx512cd</b> &lt;#ghc-flag-mavx512cd&gt;</b></dt> 
<dd>(x86 only) Enable support for AVX512-CD SIMD extensions</dd> 
<dt><b><b>-mavx512er</b> &lt;#ghc-flag-mavx512er&gt;</b></dt> 
<dd>(x86 only) Enable support for AVX512-ER SIMD extensions</dd> 
<dt><b><b>-mavx512f</b> &lt;#ghc-flag-mavx512f&gt;</b></dt> 
<dd>(x86 only) Enable support for AVX512-F SIMD extensions</dd> 
<dt><b><b>-mavx512pf</b> &lt;#ghc-flag-mavx512pf&gt;</b></dt> 
<dd>(x86 only) Enable support for AVX512-PF SIMD extensions</dd> 
<dt><b><b>-mbmi</b> &lt;#ghc-flag-mbmi&gt;</b></dt> 
<dd>(x86 only) Use BMI1 for bit manipulation operations</dd> 
<dt><b><b>-mbmi2</b> &lt;#ghc-flag-mbmi2&gt;</b></dt> 
<dd>(x86 only) Use BMI2 for bit manipulation operations</dd> 
<dt><b><b>-mfma</b> &lt;#ghc-flag-mfma&gt;</b></dt> 
<dd>Use native FMA instructions for fused multiply-add floating-point operations</dd> 
<dt><b><b>-msse</b> &lt;#ghc-flag-msse&gt;</b></dt> 
<dd>(x86 only) Use SSE for floating-point operations</dd> 
<dt><b><b>-msse2</b> &lt;#ghc-flag-msse2&gt;</b></dt> 
<dd>(x86 only) Use SSE2 for floating-point operations</dd> 
<dt><b><b>-msse3</b> &lt;#ghc-flag-msse3&gt;</b></dt> 
<dd>(x86 only) Use SSE3 for floating-point operations</dd> 
<dt><b><b>-msse4</b> &lt;#ghc-flag-msse4&gt;</b></dt> 
<dd>(x86 only) Use SSE4 for floating-point operations</dd> 
<dt><b><b>-msse4.2</b> &lt;#ghc-flag-msse4.2&gt;</b></dt> 
<dd>(x86 only) Use SSE4.2 for floating-point operations</dd>
</dl><h3>Compiler plugins</h3> <dl> 
<dt><b><b>-fclear-plugins</b> &lt;#ghc-flag-fclear-plugins&gt;</b></dt> 
<dd>Clear the list of active plugins</dd> 
<dt><b><b>-fplugin-library=⟨file-path⟩;⟨unit-id⟩;⟨module⟩;⟨args⟩</b> &lt;#ghc-flag-fplugin-library-file-path-unit-id-module-args&gt;</b></dt> 
<dd>Load a pre-compiled static plugin from an external library</dd> 
<dt><b><b>-fplugin-opt=⟨module⟩:⟨args⟩</b> &lt;#ghc-flag-fplugin-opt-module-args&gt;</b></dt> 
<dd>Give arguments to a plugin module; module must be specified with <b>-fplugin=⟨module⟩</b> &lt;#ghc-flag-fplugin-module&gt;</dd> 
<dt><b><b>-fplugin-trustworthy</b> &lt;#ghc-flag-fplugin-trustworthy&gt;</b></dt> 
<dd>Trust the used plugins and no longer mark the compiled module as unsafe</dd> 
<dt><b><b>-fplugin=⟨module⟩</b> &lt;#ghc-flag-fplugin-module&gt;</b></dt> 
<dd>Load a plugin exported by a given module</dd> 
<dt><b><b>-hide-all-plugin-packages</b> &lt;#ghc-flag-hide-all-plugin-packages&gt;</b></dt> 
<dd>Hide all packages for plugins by default</dd> 
<dt><b><b>-plugin-package ⟨pkg⟩</b> &lt;#ghc-flag-plugin-package-pkg&gt;</b></dt> 
<dd>Expose ⟨pkg⟩ for plugins</dd> 
<dt><b><b>-plugin-package-id ⟨pkg-id⟩</b> &lt;#ghc-flag-plugin-package-id-pkg-id&gt;</b></dt> 
<dd>Expose ⟨pkg-id⟩ for plugins</dd>
</dl><h3>Profiling</h3> <dl> 
<dt><b><b>-auto</b> &lt;#ghc-flag-auto&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fprof-auto-exported</b> &lt;#ghc-flag-fprof-auto-exported&gt;</dd> 
<dt><b><b>-auto-all</b> &lt;#ghc-flag-auto-all&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fprof-auto</b> &lt;#ghc-flag-fprof-auto&gt;</dd> 
<dt><b><b>-caf-all</b> &lt;#ghc-flag-caf-all&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fprof-cafs</b> &lt;#ghc-flag-fprof-cafs&gt;</dd> 
<dt><b><b>-fno-prof-count-entries</b> &lt;#ghc-flag-fno-prof-count-entries&gt;</b></dt> 
<dd>Do not collect entry counts</dd> 
<dt><b><b>-fprof-auto</b> &lt;#ghc-flag-fprof-auto&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all bindings not marked INLINE</dd> 
<dt><b><b>-fprof-auto-calls</b> &lt;#ghc-flag-fprof-auto-calls&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all call sites</dd> 
<dt><b><b>-fprof-auto-exported</b> &lt;#ghc-flag-fprof-auto-exported&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all exported bindings not marked <b>INLINE</b> &lt;#pragma-INLINE&gt;</dd> 
<dt><b><b>-fprof-auto-top</b> &lt;#ghc-flag-fprof-auto-top&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top-level bindings not marked INLINE</dd> 
<dt><b><b>-fprof-cafs</b> &lt;#ghc-flag-fprof-cafs&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all CAFs</dd> 
<dt><b><b>-fprof-callers=⟨name⟩</b> &lt;#ghc-flag-fprof-callers-name&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all call-sites of the named function.</dd> 
<dt><b><b>-fprof-late</b> &lt;#ghc-flag-fprof-late&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top level bindings <i>after</i> the core pipeline has run.</dd> 
<dt><b><b>-fprof-late-inline</b> &lt;#ghc-flag-fprof-late-inline&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top level bindings <i>after</i> the optimizer has run and retain them when inlining.</dd> 
<dt><b><b>-fprof-late-overloaded</b> &lt;#ghc-flag-fprof-late-overloaded&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all top level overloaded bindings <i>after</i> the core pipeline has run.</dd> 
<dt><b><b>-fprof-late-overloaded-calls</b> &lt;#ghc-flag-fprof-late-overloaded-calls&gt;</b></dt> 
<dd>Auto-add <b>SCC</b>\ s to all call sites that include dictionary arguments <i>after</i> the core pipeline has run.</dd> 
<dt><b><b>-fprof-manual</b> &lt;#ghc-flag-fprof-manual&gt;</b></dt> 
<dd>Process manual <b>SCC</b> annotations.</dd> 
<dt><b><b>-no-auto</b> &lt;#ghc-flag-no-auto&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fno-prof-auto</b> &lt;#ghc-flag--fprof-auto-calls&gt;</dd> 
<dt><b><b>-no-auto-all</b> &lt;#ghc-flag-no-auto-all&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fno-prof-auto</b> &lt;#ghc-flag--fprof-auto-calls&gt;</dd> 
<dt><b><b>-no-caf-all</b> &lt;#ghc-flag-no-caf-all&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-fno-prof-cafs</b> &lt;#ghc-flag--fprof-cafs&gt;</dd> 
<dt><b><b>-prof</b> &lt;#ghc-flag-prof&gt;</b></dt> 
<dd>Turn on profiling</dd> 
<dt><b><b>-ticky</b> &lt;#ghc-flag-ticky&gt;</b></dt> 
<dd>Turn on ticky-ticky profiling &lt;#ticky-ticky&gt;</dd> 
<dt><b><b>-ticky-allocd</b> &lt;#ghc-flag-ticky-allocd&gt;</b></dt> 
<dd>Track the number of times each closure type is allocated.</dd> 
<dt><b><b>-ticky-ap-thunk</b> &lt;#ghc-flag-ticky-ap-thunk&gt;</b></dt> 
<dd>Don't use standard AP thunks on order to get more reliable entry counters.</dd> 
<dt><b><b>-ticky-dyn-thunk</b> &lt;#ghc-flag-ticky-dyn-thunk&gt;</b></dt> 
<dd>Track allocations of dynamic thunks</dd> 
<dt><b><b>-ticky-LNE</b> &lt;#ghc-flag-ticky-LNE&gt;</b></dt> 
<dd>Treat join point binders similar to thunks/functions.</dd> 
<dt><b><b>-ticky-tag-checks</b> &lt;#ghc-flag-ticky-tag-checks&gt;</b></dt> 
<dd>Emit dummy ticky counters to record how many tag-inference checks tag inference avoided.</dd>
</dl><h3>Program coverage</h3> <dl> 
<dt><b><b>-fhpc</b> &lt;#ghc-flag-fhpc&gt;</b></dt> 
<dd>Turn on Haskell program coverage instrumentation</dd> 
<dt><b><b>-hpcdir⟨dir⟩</b> &lt;#ghc-flag-hpcdirdir&gt;</b></dt> 
<dd>Set the directory where GHC places <b>.mix</b> files.</dd>
</dl><h3>Recompilation checking</h3> <dl> 
<dt><b><b>-exclude-module=⟨file⟩</b> &lt;#ghc-flag-exclude-module-file&gt;</b></dt> 
<dd>Regard <b>⟨file⟩</b> as &quot;stable&quot;; i.e., exclude it from having dependencies on it.</dd> 
<dt><b><b>-fforce-recomp</b> &lt;#ghc-flag-fforce-recomp&gt;</b></dt> 
<dd>Turn off recompilation checking. This is implied by any <b>-ddump-X</b> option when compiling a single file (i.e. when using <b>-c</b> &lt;#ghc-flag-c&gt;).</dd> 
<dt><b><b>-fignore-hpc-changes</b> &lt;#ghc-flag-fignore-hpc-changes&gt;</b></dt> 
<dd>Do not recompile modules just to match changes to HPC flags. This is especially useful for avoiding recompilation when using GHCi, and is enabled by default for GHCi.</dd> 
<dt><b><b>-fignore-optim-changes</b> &lt;#ghc-flag-fignore-optim-changes&gt;</b></dt> 
<dd>Do not recompile modules just to match changes to optimisation flags. This is especially useful for avoiding recompilation when using GHCi, and is enabled by default for GHCi.</dd> 
<dt><b><b>-include-cpp-deps</b> &lt;#ghc-flag-include-cpp-deps&gt;</b></dt> 
<dd>Include preprocessor dependencies</dd> 
<dt><b><b>-include-pkg-deps</b> &lt;#ghc-flag-include-pkg-deps&gt;</b></dt> 
<dd>Regard modules imported from packages as unstable</dd>
</dl><h3>Redirecting output</h3> <dl> 
<dt><b><b>-dep-makefile ⟨file⟩</b> &lt;#ghc-flag-dep-makefile-file&gt;</b></dt> 
<dd>Use ⟨file⟩ as the makefile</dd> 
<dt><b><b>-dep-suffix ⟨suffix⟩</b> &lt;#ghc-flag-dep-suffix-suffix&gt;</b></dt> 
<dd>Make dependencies that declare that files with suffix <b>.⟨suf⟩⟨osuf⟩</b> depend on interface files with suffix <b>.⟨suf⟩hi</b></dd> 
<dt><b><b>-dumpdir ⟨dir⟩</b> &lt;#ghc-flag-dumpdir-dir&gt;</b></dt> 
<dd>redirect dump files</dd> 
<dt><b><b>-dynhisuf ⟨suffix⟩</b> &lt;#ghc-flag-dynhisuf-suffix&gt;</b></dt> 
<dd>set the suffix to use for dynamic interface files</dd> 
<dt><b><b>-dyno ⟨file⟩</b> &lt;#ghc-flag-dyno-file&gt;</b></dt> 
<dd>set dynamic output filename</dd> 
<dt><b><b>-dynohi ⟨file⟩</b> &lt;#ghc-flag-dynohi-file&gt;</b></dt> 
<dd>set the filename in which to put the dynamic interface</dd> 
<dt><b><b>-dynosuf ⟨suffix⟩</b> &lt;#ghc-flag-dynosuf-suffix&gt;</b></dt> 
<dd>set the dynamic output file suffix</dd> 
<dt><b><b>-hcsuf ⟨suffix⟩</b> &lt;#ghc-flag-hcsuf-suffix&gt;</b></dt> 
<dd>set the suffix to use for intermediate C files</dd> 
<dt><b><b>-hidir ⟨dir⟩</b> &lt;#ghc-flag-hidir-dir&gt;</b></dt> 
<dd>set directory for interface files</dd> 
<dt><b><b>-hiedir ⟨dir⟩</b> &lt;#ghc-flag-hiedir-dir&gt;</b></dt> 
<dd>set directory for extended interface files</dd> 
<dt><b><b>-hiesuf ⟨suffix⟩</b> &lt;#ghc-flag-hiesuf-suffix&gt;</b></dt> 
<dd>set the suffix to use for extended interface files</dd> 
<dt><b><b>-hisuf ⟨suffix⟩</b> &lt;#ghc-flag-hisuf-suffix&gt;</b></dt> 
<dd>set the suffix to use for interface files</dd> 
<dt><b><b>-o ⟨file⟩</b> &lt;#ghc-flag-o-file&gt;</b></dt> 
<dd>set output filename</dd> 
<dt><b><b>-odir ⟨dir⟩</b> &lt;#ghc-flag-odir-dir&gt;</b></dt> 
<dd>set directory for object files</dd> 
<dt><b><b>-ohi ⟨file⟩</b> &lt;#ghc-flag-ohi-file&gt;</b></dt> 
<dd>set the filename in which to put the interface</dd> 
<dt><b><b>-osuf ⟨suffix⟩</b> &lt;#ghc-flag-osuf-suffix&gt;</b></dt> 
<dd>set the output file suffix</dd> 
<dt><b><b>-outputdir ⟨dir⟩</b> &lt;#ghc-flag-outputdir-dir&gt;</b></dt> 
<dd>set output directory</dd> 
<dt><b><b>-stubdir ⟨dir⟩</b> &lt;#ghc-flag-stubdir-dir&gt;</b></dt> 
<dd>redirect FFI stub files</dd>
</dl><h3>Temporary files</h3> <dl> 
<dt><b><b>-tmpdir ⟨dir⟩</b> &lt;#ghc-flag-tmpdir-dir&gt;</b></dt> 
<dd>set the directory for temporary files</dd>
</dl><h3>Verbosity options</h3> <dl> 
<dt><b><b>-fabstract-refinement-hole-fits</b> &lt;#ghc-flag-fabstract-refinement-hole-fits&gt;</b></dt> 
<dd><i>default: off.</i> Toggles whether refinements where one or more of the holes are abstract are reported.</dd> 
<dt><b><b>-fdefer-diagnostics</b> &lt;#ghc-flag-fdefer-diagnostics&gt;</b></dt> 
<dd>Defer and group diagnostic messages by severity</dd> 
<dt><b><b>-fdiagnostics-as-json</b> &lt;#ghc-flag-fdiagnostics-as-json&gt;</b></dt> 
<dd>Output diagnostics in Json format specified by JSON schema</dd> 
<dt><b><b>-fdiagnostics-color=⟨always|auto|never⟩</b> &lt;#ghc-flag-fdiagnostics-color-always-auto-never&gt;</b></dt> 
<dd>Use colors in error messages</dd> 
<dt><b><b>-fdiagnostics-show-caret</b> &lt;#ghc-flag-fdiagnostics-show-caret&gt;</b></dt> 
<dd>Whether to show snippets of original source code</dd> 
<dt><b><b>-ferror-spans</b> &lt;#ghc-flag-ferror-spans&gt;</b></dt> 
<dd>Output full span in error messages</dd> 
<dt><b><b>-fhide-source-paths</b> &lt;#ghc-flag-fhide-source-paths&gt;</b></dt> 
<dd>hide module source and object paths</dd> 
<dt><b><b>-fkeep-going</b> &lt;#ghc-flag-fkeep-going&gt;</b></dt> 
<dd>Continue compilation as far as possible on errors</dd> 
<dt><b><b>-fmax-refinement-hole-fits=⟨n⟩</b> &lt;#ghc-flag-fmax-refinement-hole-fits-n&gt;</b></dt> 
<dd><i>default: 6.</i> Set the maximum number of refinement hole fits for typed holes to display in type error messages.</dd> 
<dt><b><b>-fmax-relevant-binds=⟨n⟩</b> &lt;#ghc-flag-fmax-relevant-binds-n&gt;</b></dt> 
<dd><i>default: 6.</i> Set the maximum number of bindings to display in type error messages.</dd> 
<dt><b><b>-fmax-valid-hole-fits=⟨n⟩</b> &lt;#ghc-flag-fmax-valid-hole-fits-n&gt;</b></dt> 
<dd><i>default: 6.</i> Set the maximum number of valid hole fits for typed holes to display in type error messages.</dd> 
<dt><b><b>-fno-show-valid-hole-fits</b> &lt;#ghc-flag-fno-show-valid-hole-fits&gt;</b></dt> 
<dd>Disables showing a list of valid hole fits for typed holes in type error messages.</dd> 
<dt><b><b>-fno-sort-valid-hole-fits</b> &lt;#ghc-flag-fno-sort-valid-hole-fits&gt;</b></dt> 
<dd>Disables the sorting of the list of valid hole fits for typed holes in type error messages.</dd> 
<dt><b><b>-fprint-axiom-incomps</b> &lt;#ghc-flag-fprint-axiom-incomps&gt;</b></dt> 
<dd>Display equation incompatibilities in closed type families</dd> 
<dt><b><b>-fprint-equality-relations</b> &lt;#ghc-flag-fprint-equality-relations&gt;</b></dt> 
<dd>Distinguish between equality relations when printing</dd> 
<dt><b><b>-fprint-error-index-links=⟨always|auto|never⟩</b> &lt;#ghc-flag-fprint-error-index-links-always-auto-never&gt;</b></dt> 
<dd>Whether to emit diagnostic codes as ANSI hyperlinks to the Haskell Error Index.</dd> 
<dt><b><b>-fprint-expanded-synonyms</b> &lt;#ghc-flag-fprint-expanded-synonyms&gt;</b></dt> 
<dd>In type errors, also print type-synonym-expanded types.</dd> 
<dt><b><b>-fprint-explicit-coercions</b> &lt;#ghc-flag-fprint-explicit-coercions&gt;</b></dt> 
<dd>Print coercions in types</dd> 
<dt><b><b>-fprint-explicit-foralls</b> &lt;#ghc-flag-fprint-explicit-foralls&gt;</b></dt> 
<dd>Print explicit <b>forall</b> quantification in types. See also <b>ExplicitForAll</b> &lt;#extension-ExplicitForAll&gt;</dd> 
<dt><b><b>-fprint-explicit-kinds</b> &lt;#ghc-flag-fprint-explicit-kinds&gt;</b></dt> 
<dd>Print explicit kind foralls and kind arguments in types. See also <b>KindSignatures</b> &lt;#extension-KindSignatures&gt;</dd> 
<dt><b><b>-fprint-explicit-runtime-reps</b> &lt;#ghc-flag-fprint-explicit-runtime-reps&gt;</b></dt> 
<dd>Print <b>RuntimeRep</b> and <b>Levity</b> variables in types which are runtime-representation polymorphic.</dd> 
<dt><b><b>-fprint-potential-instances</b> &lt;#ghc-flag-fprint-potential-instances&gt;</b></dt> 
<dd>display all available instances in type error messages</dd> 
<dt><b><b>-fprint-redundant-promotion-ticks</b> &lt;#ghc-flag-fprint-redundant-promotion-ticks&gt;</b></dt> 
<dd>Print redundant <b>DataKinds</b> &lt;#extension-DataKinds&gt; promotion ticks</dd> 
<dt><b><b>-fprint-typechecker-elaboration</b> &lt;#ghc-flag-fprint-typechecker-elaboration&gt;</b></dt> 
<dd>Print extra information from typechecker.</dd> 
<dt><b><b>-fprint-unicode-syntax</b> &lt;#ghc-flag-fprint-unicode-syntax&gt;</b></dt> 
<dd>Use unicode syntax when printing expressions, types and kinds. See also <b>UnicodeSyntax</b> &lt;#extension-UnicodeSyntax&gt;</dd> 
<dt><b><b>-frefinement-level-hole-fits=⟨n⟩</b> &lt;#ghc-flag-frefinement-level-hole-fits-n&gt;</b></dt> 
<dd><i>default: off.</i> Sets the level of refinement of the refinement hole fits, where level <b>n</b> means that hole fits of up to <b>n</b> holes will be considered.</dd> 
<dt><b><b>-freverse-errors</b> &lt;#ghc-flag-freverse-errors&gt;</b></dt> 
<dd>Output errors in reverse order</dd> 
<dt><b><b>-fshow-docs-of-hole-fits</b> &lt;#ghc-flag-fshow-docs-of-hole-fits&gt;</b></dt> 
<dd>Toggles whether to show the documentation of the valid hole fits in the output.</dd> 
<dt><b><b>-fshow-error-context</b> &lt;#ghc-flag-fshow-error-context&gt;</b></dt> 
<dd>Whether to show textual information about error context</dd> 
<dt><b><b>-fshow-hole-constraints</b> &lt;#ghc-flag-fshow-hole-constraints&gt;</b></dt> 
<dd>Show constraints when reporting typed holes.</dd> 
<dt><b><b>-fshow-hole-matches-of-hole-fits</b> &lt;#ghc-flag-fshow-hole-matches-of-hole-fits&gt;</b></dt> 
<dd>Toggles whether to show the type of the additional holes in refinement hole fits.</dd> 
<dt><b><b>-fshow-provenance-of-hole-fits</b> &lt;#ghc-flag-fshow-provenance-of-hole-fits&gt;</b></dt> 
<dd>Toggles whether to show the provenance of the valid hole fits in the output.</dd> 
<dt><b><b>-fshow-type-app-of-hole-fits</b> &lt;#ghc-flag-fshow-type-app-of-hole-fits&gt;</b></dt> 
<dd>Toggles whether to show the type application of the valid hole fits in the output.</dd> 
<dt><b><b>-fshow-type-app-vars-of-hole-fits</b> &lt;#ghc-flag-fshow-type-app-vars-of-hole-fits&gt;</b></dt> 
<dd>Toggles whether to show what type each quantified variable takes in a valid hole fit.</dd> 
<dt><b><b>-fshow-type-of-hole-fits</b> &lt;#ghc-flag-fshow-type-of-hole-fits&gt;</b></dt> 
<dd>Toggles whether to show the type of the valid hole fits in the output.</dd> 
<dt><b><b>-fsort-by-size-hole-fits</b> &lt;#ghc-flag-fsort-by-size-hole-fits&gt;</b></dt> 
<dd>Sort valid hole fits by size.</dd> 
<dt><b><b>-fsort-by-subsumption-hole-fits</b> &lt;#ghc-flag-fsort-by-subsumption-hole-fits&gt;</b></dt> 
<dd>Sort valid hole fits by subsumption.</dd> 
<dt><b><b>-funclutter-valid-hole-fits</b> &lt;#ghc-flag-funclutter-valid-hole-fits&gt;</b></dt> 
<dd>Unclutter the list of valid hole fits by not showing provenance nor type applications of suggestions.</dd> 
<dt><b><b>-Rghc-timing</b> &lt;#ghc-flag-Rghc-timing&gt;</b></dt> 
<dd>Summarise timing stats for GHC (same as <b>+RTS -tstderr</b>).</dd> 
<dt><b><b>-v</b> &lt;#ghc-flag-v&gt;</b></dt> 
<dd>verbose mode (equivalent to <b>-v3</b>)</dd> 
<dt><b><b>-v⟨n⟩</b> &lt;#ghc-flag-vn&gt;</b></dt> 
<dd>set verbosity level</dd>
</dl><h3>Warnings</h3> <dl> 
<dt><b><b>-fenable-th-splice-warnings</b> &lt;#ghc-flag-fenable-th-splice-warnings&gt;</b></dt> 
<dd>Generate warnings for Template Haskell splices</dd> 
<dt><b><b>-fhelpful-errors</b> &lt;#ghc-flag-fhelpful-errors&gt;</b></dt> 
<dd>Make suggestions for mis-spelled names.</dd> 
<dt><b><b>-fmax-pmcheck-models=⟨n⟩</b> &lt;#ghc-flag-fmax-pmcheck-models-n&gt;</b></dt> 
<dd>soft limit on the number of parallel models the pattern match checker should check a pattern match clause against</dd> 
<dt><b><b>-fshow-warning-groups</b> &lt;#ghc-flag-fshow-warning-groups&gt;</b></dt> 
<dd>show which group an emitted warning belongs to.</dd> 
<dt><b><b>-fvia-C</b> &lt;#ghc-flag-fvia-C&gt;</b></dt> 
<dd>use the C code generator</dd> 
<dt><b><b>-W</b> &lt;#ghc-flag-W&gt;</b></dt> 
<dd>enable normal warnings</dd> 
<dt><b><b>-w</b> &lt;#ghc-flag-w&gt;</b></dt> 
<dd>disable all warnings</dd> 
<dt><b><b>-Wall</b> &lt;#ghc-flag-Wall&gt;</b></dt> 
<dd>enable almost all warnings (details in Warnings and sanity-checking &lt;#options-sanity&gt;)</dd> 
<dt><b><b>-Wall-missed-specialisations</b> &lt;#ghc-flag-Wall-missed-specialisations&gt;</b></dt> 
<dd>warn when specialisation of any overloaded function fails.</dd> 
<dt><b><b>-Wall-missed-specializations</b> &lt;#ghc-flag-Wall-missed-specializations&gt;</b></dt> 
<dd>alias for <b>-Wall-missed-specialisations</b> &lt;#ghc-flag-Wall-missed-specialisations&gt;</dd> 
<dt><b><b>-Wambiguous-fields</b> &lt;#ghc-flag-Wambiguous-fields&gt;</b></dt> 
<dd>warn about ambiguous field selectors or updates</dd> 
<dt><b><b>-Wauto-orphans</b> &lt;#ghc-flag-Wauto-orphans&gt;</b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-Wbadly-staged-types</b> &lt;#ghc-flag-Wbadly-staged-types&gt;</b></dt> 
<dd>warn when type binding is used at the wrong TH stage.</dd> 
<dt><b><b>-Wcompat</b> &lt;#ghc-flag-Wcompat&gt;</b></dt> 
<dd>enable future compatibility warnings (details in Warnings and sanity-checking &lt;#options-sanity&gt;)</dd> 
<dt><b><b>-Wcompat-unqualified-imports</b> &lt;#ghc-flag-Wcompat-unqualified-imports&gt;</b></dt> 
<dd>Report unqualified imports of core libraries which are expected to cause compatibility problems in future releases.</dd> 
<dt><b><b>-Wcpp-undef</b> &lt;#ghc-flag-Wcpp-undef&gt;</b></dt> 
<dd>warn on uses of the <i>#if</i> directive on undefined identifiers</dd> 
<dt><b><b>-Wdata-kinds-tc</b> &lt;#ghc-flag-Wdata-kinds-tc&gt;</b></dt> 
<dd>warn when an illegal use of a type or kind without <b>DataKinds</b> &lt;#extension-DataKinds&gt; is caught by the typechecker</dd> 
<dt><b><b>-Wdefault</b> &lt;#ghc-flag-Wdefault&gt;</b></dt> 
<dd>enable default flags</dd> 
<dt><b><b>-Wdefaulted-exception-context</b> &lt;#ghc-flag-Wdefaulted-exception-context&gt;</b></dt> 
<dd>warn when an Control.Exception.Context.ExceptionContext &lt;docs/users_guide/../libraries/base-4.20.2.0-inplace/Control-Exception-Context.html#t:ExceptionContext&gt; implicit parameter is defaulted to Control.Exception.Context.emptyExceptionContext &lt;docs/users_guide/../libraries/base-4.20.2.0-inplace/Control-Exception-Context.html#v:emptyExceptionContext&gt;.</dd> 
<dt><b><b>-Wdeferred-out-of-scope-variables</b> &lt;#ghc-flag-Wdeferred-out-of-scope-variables&gt;</b></dt> 
<dd>Report warnings when variable out-of-scope errors are deferred until runtime &lt;#defer-type-errors&gt;. See <b>-fdefer-out-of-scope-variables</b> &lt;#ghc-flag-fdefer-out-of-scope-variables&gt;.</dd> 
<dt><b><b>-Wdeferred-type-errors</b> &lt;#ghc-flag-Wdeferred-type-errors&gt;</b></dt> 
<dd>Report warnings when deferred type errors &lt;#defer-type-errors&gt; are enabled. This option is enabled by default. See <b>-fdefer-type-errors</b> &lt;#ghc-flag-fdefer-type-errors&gt;.</dd> 
<dt><b><b>-Wdeprecated-flags</b> &lt;#ghc-flag-Wdeprecated-flags&gt;</b></dt> 
<dd>warn about uses of commandline flags that are deprecated</dd> 
<dt><b><b>-Wdeprecated-type-abstractions</b> &lt;#ghc-flag-Wdeprecated-type-abstractions&gt;</b></dt> 
<dd>warn when type abstractions in constructor patterns are used without enabling <b>TypeApplications</b> &lt;#extension-TypeApplications&gt;</dd> 
<dt><b><b>-Wdeprecations</b> &lt;#ghc-flag-Wdeprecations&gt;</b></dt> 
<dd>warn about uses of functions &amp; types that have DEPRECATED pragmas, or WARNING pragmas with the <b>deprecated</b> category.</dd> 
<dt><b><b>-Wderiving-defaults</b> &lt;#ghc-flag-Wderiving-defaults&gt;</b></dt> 
<dd>warn about default deriving when using both <b>DeriveAnyClass</b> &lt;#extension-DeriveAnyClass&gt; and <b>GeneralizedNewtypeDeriving</b> &lt;#extension-GeneralizedNewtypeDeriving&gt;</dd> 
<dt><b><b>-Wderiving-typeable</b> &lt;#ghc-flag-Wderiving-typeable&gt;</b></dt> 
<dd>warn when Typeable is derived</dd> 
<dt><b><b>-Wdodgy-exports</b> &lt;#ghc-flag-Wdodgy-exports&gt;</b></dt> 
<dd>warn about dodgy exports</dd> 
<dt><b><b>-Wdodgy-foreign-imports</b> &lt;#ghc-flag-Wdodgy-foreign-imports&gt;</b></dt> 
<dd>warn about dodgy foreign imports</dd> 
<dt><b><b>-Wdodgy-imports</b> &lt;#ghc-flag-Wdodgy-imports&gt;</b></dt> 
<dd>warn about dodgy imports</dd> 
<dt><b><b>-Wduplicate-constraints</b> &lt;#ghc-flag-Wduplicate-constraints&gt;</b></dt> 
<dd>warn when a constraint appears duplicated in a type signature</dd> 
<dt><b><b>-Wduplicate-exports</b> &lt;#ghc-flag-Wduplicate-exports&gt;</b></dt> 
<dd>warn when an entity is exported multiple times</dd> 
<dt><b><b>-Wempty-enumerations</b> &lt;#ghc-flag-Wempty-enumerations&gt;</b></dt> 
<dd>warn about enumerations that are empty</dd> 
<dt><b><b>-Werror</b> &lt;#ghc-flag--Wwarn&gt;</b></dt> 
<dd>make warnings fatal</dd> 
<dt><b><b>-Weverything</b> &lt;#ghc-flag-Weverything&gt;</b></dt> 
<dd>enable all warnings supported by GHC</dd> 
<dt><b><b>-Wextended-warnings</b> &lt;#ghc-flag-Wextended-warnings&gt;</b></dt> 
<dd>warn about uses of functions &amp; types that have WARNING or DEPRECATED pragmas, across all categories</dd> 
<dt><b><b>-Wextra</b> &lt;#ghc-flag-Wextra&gt;</b></dt> 
<dd>alias for <b>-W</b> &lt;#ghc-flag-W&gt;</dd> 
<dt><b><b>-Wforall-identifier</b> &lt;#ghc-flag-Wforall-identifier&gt;</b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-Wgadt-mono-local-binds</b> &lt;#ghc-flag-Wgadt-mono-local-binds&gt;</b></dt> 
<dd>warn when pattern matching on a GADT without MonoLocalBinds</dd> 
<dt><b><b>-Whi-shadowing</b> &lt;#ghc-flag-Whi-shadowing&gt;</b></dt> 
<dd><i>(deprecated)</i> warn when a <b>.hi</b> file in the current directory shadows a library</dd> 
<dt><b><b>-Widentities</b> &lt;#ghc-flag-Widentities&gt;</b></dt> 
<dd>warn about uses of Prelude numeric conversions that are probably the identity (and hence could be omitted)</dd> 
<dt><b><b>-Wimplicit-kind-vars</b> &lt;#ghc-flag-Wimplicit-kind-vars&gt;</b></dt> 
<dd><i>(deprecated)</i> warn when kind variables are implicitly quantified over.</dd> 
<dt><b><b>-Wimplicit-lift</b> &lt;#ghc-flag-Wimplicit-lift&gt;</b></dt> 
<dd>warn about implicit <b>lift</b> in Template Haskell quotes</dd> 
<dt><b><b>-Wimplicit-prelude</b> &lt;#ghc-flag-Wimplicit-prelude&gt;</b></dt> 
<dd>warn when the Prelude is implicitly imported</dd> 
<dt><b><b>-Wimplicit-rhs-quantification</b> &lt;#ghc-flag-Wimplicit-rhs-quantification&gt;</b></dt> 
<dd>warn when type variables on the RHS of a type synonym are implicitly quantified</dd> 
<dt><b><b>-Winaccessible-code</b> &lt;#ghc-flag-Winaccessible-code&gt;</b></dt> 
<dd>warn about inaccessible code</dd> 
<dt><b><b>-Wincomplete-export-warnings</b> &lt;#ghc-flag-Wincomplete-export-warnings&gt;</b></dt> 
<dd>warn when some but not all of exports for a name are warned about</dd> 
<dt><b><b>-Wincomplete-patterns</b> &lt;#ghc-flag-Wincomplete-patterns&gt;</b></dt> 
<dd>warn when a pattern match could fail</dd> 
<dt><b><b>-Wincomplete-record-selectors</b> &lt;#ghc-flag-Wincomplete-record-selectors&gt;</b></dt> 
<dd>warn when a record selector application could fail</dd> 
<dt><b><b>-Wincomplete-record-updates</b> &lt;#ghc-flag-Wincomplete-record-updates&gt;</b></dt> 
<dd>warn when a record update could fail</dd> 
<dt><b><b>-Wincomplete-uni-patterns</b> &lt;#ghc-flag-Wincomplete-uni-patterns&gt;</b></dt> 
<dd>warn when a pattern match in a lambda expression, pattern binding or a lazy pattern could fail</dd> 
<dt><b><b>-Winconsistent-flags</b> &lt;#ghc-flag-Winconsistent-flags&gt;</b></dt> 
<dd>warn when command line options are inconsistent in some way.</dd> 
<dt><b><b>-Winferred-safe-imports</b> &lt;#ghc-flag-Winferred-safe-imports&gt;</b></dt> 
<dd>warn when an explicitly Safe Haskell module imports a Safe-Inferred one</dd> 
<dt><b><b>-Winline-rule-shadowing</b> &lt;#ghc-flag-Winline-rule-shadowing&gt;</b></dt> 
<dd>Warn if a rewrite RULE might fail to fire because the function might be inlined before the rule has a chance to fire. See How rules interact with INLINE/NOINLINE pragmas &lt;#rules-inline&gt;.</dd> 
<dt><b><b>-Winvalid-haddock</b> &lt;#ghc-flag-Winvalid-haddock&gt;</b></dt> 
<dd>warn when a Haddock comment occurs in an invalid position</dd> 
<dt><b><b>-Wloopy-superclass-solve</b> &lt;#ghc-flag-Wloopy-superclass-solve&gt;</b></dt> 
<dd><i>(deprecated)</i> warn when creating potentially-loopy superclass constraint evidence</dd> 
<dt><b><b>-Wmisplaced-pragmas</b> &lt;#ghc-flag-Wmisplaced-pragmas&gt;</b></dt> 
<dd>warn about uses of file header pragmas in the module body</dd> 
<dt><b><b>-Wmissed-extra-shared-lib</b> &lt;#ghc-flag-Wmissed-extra-shared-lib&gt;</b></dt> 
<dd>Warn when GHCi can't load a shared lib.</dd> 
<dt><b><b>-Wmissed-specialisations</b> &lt;#ghc-flag-Wmissed-specialisations&gt;</b></dt> 
<dd>warn when specialisation of an imported, overloaded function fails.</dd> 
<dt><b><b>-Wmissed-specializations</b> &lt;#ghc-flag-Wmissed-specializations&gt;</b></dt> 
<dd>alias for <b>-Wmissed-specialisations</b> &lt;#ghc-flag-Wmissed-specialisations&gt;</dd> 
<dt><b><b>-Wmissing-deriving-strategies</b> &lt;#ghc-flag-Wmissing-deriving-strategies&gt;</b></dt> 
<dd>warn when a deriving clause is missing a deriving strategy</dd> 
<dt><b><b>-Wmissing-export-lists</b> &lt;#ghc-flag-Wmissing-export-lists&gt;</b></dt> 
<dd>warn when a module declaration does not explicitly list all exports</dd> 
<dt><b><b>-Wmissing-exported-pattern-synonym-signatures</b> &lt;#ghc-flag-Wmissing-exported-pattern-synonym-signatures&gt;</b></dt> 
<dd>warn about pattern synonyms without signatures, only if they are exported</dd> 
<dt><b><b>-Wmissing-exported-signatures</b> &lt;#ghc-flag-Wmissing-exported-signatures&gt;</b></dt> 
<dd>warn about top-level functions without signatures, only if they are exported</dd> 
<dt><b><b>-Wmissing-exported-sigs</b> &lt;#ghc-flag-Wmissing-exported-sigs&gt;</b></dt> 
<dd><i>(deprecated)</i> warn about top-level functions without signatures, only if they are exported. takes precedence over -Wmissing-signatures</dd> 
<dt><b><b>-Wmissing-fields</b> &lt;#ghc-flag-Wmissing-fields&gt;</b></dt> 
<dd>warn when fields of a record are uninitialised</dd> 
<dt><b><b>-Wmissing-home-modules</b> &lt;#ghc-flag-Wmissing-home-modules&gt;</b></dt> 
<dd>warn when encountering a home module imported, but not listed on the command line. Useful for cabal to ensure GHC won't pick up modules, not listed neither in <b>exposed-modules</b>, nor in <b>other-modules</b>.</dd> 
<dt><b><b>-Wmissing-import-lists</b> &lt;#ghc-flag-Wmissing-import-lists&gt;</b></dt> 
<dd>warn when an import declaration does not explicitly list all the names brought into scope</dd> 
<dt><b><b>-Wmissing-kind-signatures</b> &lt;#ghc-flag-Wmissing-kind-signatures&gt;</b></dt> 
<dd>warn when type declarations don't have kind signatures nor CUSKs</dd> 
<dt><b><b>-Wmissing-local-signatures</b> &lt;#ghc-flag-Wmissing-local-signatures&gt;</b></dt> 
<dd>warn about polymorphic local bindings without signatures</dd> 
<dt><b><b>-Wmissing-local-sigs</b> &lt;#ghc-flag-Wmissing-local-sigs&gt;</b></dt> 
<dd><i>(deprecated)</i> warn about polymorphic local bindings without signatures</dd> 
<dt><b><b>-Wmissing-methods</b> &lt;#ghc-flag-Wmissing-methods&gt;</b></dt> 
<dd>warn when class methods are undefined</dd> 
<dt><b><b>-Wmissing-monadfail-instances</b> &lt;#ghc-flag-Wmissing-monadfail-instances&gt;</b></dt> 
<dd><i>(deprecated)</i> Warn when a failable pattern is used in a do-block that does not have a <b>MonadFail</b> instance.</dd> 
<dt><b><b>-Wmissing-pattern-synonym-signatures</b> &lt;#ghc-flag-Wmissing-pattern-synonym-signatures&gt;</b></dt> 
<dd>warn when pattern synonyms do not have type signatures</dd> 
<dt><b><b>-Wmissing-poly-kind-signatures</b> &lt;#ghc-flag-Wmissing-poly-kind-signatures&gt;</b></dt> 
<dd>warn when inferred polykinded type or class declaration don't have kind signatures nor CUSKs</dd> 
<dt><b><b>-Wmissing-role-annotations</b> &lt;#ghc-flag-Wmissing-role-annotations&gt;</b></dt> 
<dd>warn when type declarations don't have role annotations</dd> 
<dt><b><b>-Wmissing-safe-haskell-mode</b> &lt;#ghc-flag-Wmissing-safe-haskell-mode&gt;</b></dt> 
<dd>warn when the Safe Haskell mode is not explicitly specified.</dd> 
<dt><b><b>-Wmissing-signatures</b> &lt;#ghc-flag-Wmissing-signatures&gt;</b></dt> 
<dd>warn about top-level functions without signatures</dd> 
<dt><b><b>-Wmissing-space-after-bang</b> &lt;#ghc-flag-Wmissing-space-after-bang&gt;</b></dt> 
<dd><i>(deprecated)</i> Does nothing</dd> 
<dt><b><b>-Wmonomorphism-restriction</b> &lt;#ghc-flag-Wmonomorphism-restriction&gt;</b></dt> 
<dd>warn when the Monomorphism Restriction is applied</dd> 
<dt><b><b>-Wname-shadowing</b> &lt;#ghc-flag-Wname-shadowing&gt;</b></dt> 
<dd>warn when names are shadowed</dd> 
<dt><b><b>-Wnoncanonical-monad-instances</b> &lt;#ghc-flag-Wnoncanonical-monad-instances&gt;</b></dt> 
<dd>warn when <b>Applicative</b> or <b>Monad</b> instances have noncanonical definitions of <b>return</b>, <b>pure</b>, <b>(&gt;&gt;)</b>, or <b>(*&gt;)</b>. See flag description in Warnings and sanity-checking &lt;#options-sanity&gt; for more details.</dd> 
<dt><b><b>-Wnoncanonical-monadfail-instances</b> &lt;#ghc-flag-Wnoncanonical-monadfail-instances&gt;</b></dt> 
<dd><i>(deprecated)</i> warn when <b>Monad</b> or <b>MonadFail</b> instances have noncanonical definitions of <b>fail</b>.</dd> 
<dt><b><b>-Wnoncanonical-monoid-instances</b> &lt;#ghc-flag-Wnoncanonical-monoid-instances&gt;</b></dt> 
<dd>warn when <b>Semigroup</b> or <b>Monoid</b> instances have noncanonical definitions of <b>(&lt;&gt;)</b> or <b>mappend</b>. See flag description in Warnings and sanity-checking &lt;#options-sanity&gt; for more details.</dd> 
<dt><b><b>-Wnot</b> &lt;#ghc-flag-Wnot&gt;</b></dt> 
<dd><i>(deprecated)</i> Alias for <b>-w</b> &lt;#ghc-flag-w&gt;</dd> 
<dt><b><b>-Woperator-whitespace</b> &lt;#ghc-flag-Woperator-whitespace&gt;</b></dt> 
<dd>warn on prefix, suffix, and tight infix uses of infix operators</dd> 
<dt><b><b>-Woperator-whitespace-ext-conflict</b> &lt;#ghc-flag-Woperator-whitespace-ext-conflict&gt;</b></dt> 
<dd>warn on uses of infix operators that would be parsed differently were a particular GHC extension enabled</dd> 
<dt><b><b>-Worphans</b> &lt;#ghc-flag-Worphans&gt;</b></dt> 
<dd>warn when the module contains orphan instance declarations or rewrite rules &lt;#orphan-modules&gt;</dd> 
<dt><b><b>-Woverflowed-literals</b> &lt;#ghc-flag-Woverflowed-literals&gt;</b></dt> 
<dd>warn about literals that will overflow their type</dd> 
<dt><b><b>-Woverlapping-patterns</b> &lt;#ghc-flag-Woverlapping-patterns&gt;</b></dt> 
<dd>warn about overlapping patterns</dd> 
<dt><b><b>-Wpartial-fields</b> &lt;#ghc-flag-Wpartial-fields&gt;</b></dt> 
<dd>warn when defining a partial record field.</dd> 
<dt><b><b>-Wpartial-type-signatures</b> &lt;#ghc-flag-Wpartial-type-signatures&gt;</b></dt> 
<dd>warn about holes in partial type signatures when <b>PartialTypeSignatures</b> &lt;#extension-PartialTypeSignatures&gt; is enabled. Not applicable when <b>PartialTypeSignatures</b> &lt;#extension-PartialTypeSignatures&gt; is not enabled, in which case errors are generated for such holes.</dd> 
<dt><b><b>-Wprepositive-qualified-module</b> &lt;#ghc-flag-Wprepositive-qualified-module&gt;</b></dt> 
<dd>Report imports with a leading/prepositive &quot;qualified&quot;</dd> 
<dt><b><b>-Wredundant-bang-patterns</b> &lt;#ghc-flag-Wredundant-bang-patterns&gt;</b></dt> 
<dd>Warn about redundant bang patterns.</dd> 
<dt><b><b>-Wredundant-constraints</b> &lt;#ghc-flag-Wredundant-constraints&gt;</b></dt> 
<dd>Have the compiler warn about redundant constraints in type signatures.</dd> 
<dt><b><b>-Wredundant-record-wildcards</b> &lt;#ghc-flag-Wredundant-record-wildcards&gt;</b></dt> 
<dd>Warn about record wildcard matches when the wildcard binds no patterns.</dd> 
<dt><b><b>-Wredundant-strictness-flags</b> &lt;#ghc-flag-Wredundant-strictness-flags&gt;</b></dt> 
<dd>Warn about redundant strictness flags.</dd> 
<dt><b><b>-Wsafe</b> &lt;#ghc-flag-Wsafe&gt;</b></dt> 
<dd>warn if the module being compiled is regarded to be safe.</dd> 
<dt><b><b>-Wsemigroup</b> &lt;#ghc-flag-Wsemigroup&gt;</b></dt> 
<dd><i>(deprecated)</i> Warn when a <b>Monoid</b> is not <b>Semigroup</b>, and on non-<b>Semigroup</b> definitions of <b>(&lt;&gt;)</b></dd> 
<dt><b><b>-Wsimplifiable-class-constraints</b> &lt;#ghc-flag-Wsimplifiable-class-constraints&gt;</b></dt> 
<dd>Warn about class constraints in a type signature that can be simplified using a top-level instance declaration.</dd> 
<dt><b><b>-Wstar-binder</b> &lt;#ghc-flag-Wstar-binder&gt;</b></dt> 
<dd>warn about binding the <b>(*)</b> type operator despite <b>StarIsType</b> &lt;#extension-StarIsType&gt;</dd> 
<dt><b><b>-Wstar-is-type</b> &lt;#ghc-flag-Wstar-is-type&gt;</b></dt> 
<dd>warn when <b>*</b> is used to mean <b>Data.Kind.Type</b></dd> 
<dt><b><b>-Wtabs</b> &lt;#ghc-flag-Wtabs&gt;</b></dt> 
<dd>warn if there are tabs in the source file</dd> 
<dt><b><b>-Wterm-variable-capture</b> &lt;#ghc-flag-Wterm-variable-capture&gt;</b></dt> 
<dd>warn when an implicitly quantified type variable captures a term's name</dd> 
<dt><b><b>-Wtrustworthy-safe</b> &lt;#ghc-flag-Wtrustworthy-safe&gt;</b></dt> 
<dd>warn if the module being compiled is marked as <b>Trustworthy</b> &lt;#extension-Trustworthy&gt; but it could instead be marked as <b>Safe</b> &lt;#extension-Safe&gt;, a more informative bound.</dd> 
<dt><b><b>-Wtype-defaults</b> &lt;#ghc-flag-Wtype-defaults&gt;</b></dt> 
<dd>warn when defaulting happens</dd> 
<dt><b><b>-Wtype-equality-out-of-scope</b> &lt;#ghc-flag-Wtype-equality-out-of-scope&gt;</b></dt> 
<dd>warn when type equality <b>a ~ b</b> is used despite being out of scope</dd> 
<dt><b><b>-Wtype-equality-requires-operators</b> &lt;#ghc-flag-Wtype-equality-requires-operators&gt;</b></dt> 
<dd>warn when type equality <b>a ~ b</b> is used despite being out of scope</dd> 
<dt><b><b>-Wtyped-holes</b> &lt;#ghc-flag-Wtyped-holes&gt;</b></dt> 
<dd>Report warnings when typed hole &lt;#typed-holes&gt; errors are deferred until runtime &lt;#defer-type-errors&gt;. See <b>-fdefer-typed-holes</b> &lt;#ghc-flag-fdefer-typed-holes&gt;.</dd> 
<dt><b><b>-Wunbanged-strict-patterns</b> &lt;#ghc-flag-Wunbanged-strict-patterns&gt;</b></dt> 
<dd>warn on pattern bind of unlifted variable that is neither bare nor banged</dd> 
<dt><b><b>-Wunicode-bidirectional-format-characters</b> &lt;#ghc-flag-Wunicode-bidirectional-format-characters&gt;</b></dt> 
<dd>warn about the usage of unicode bidirectional layout override characters</dd> 
<dt><b><b>-Wunrecognised-pragmas</b> &lt;#ghc-flag-Wunrecognised-pragmas&gt;</b></dt> 
<dd>warn about uses of pragmas that GHC doesn't recognise</dd> 
<dt><b><b>-Wunrecognised-warning-flags</b> &lt;#ghc-flag-Wunrecognised-warning-flags&gt;</b></dt> 
<dd>throw a warning when an unrecognised <b>-W...</b> flag is encountered on the command line.</dd> 
<dt><b><b>-Wunsafe</b> &lt;#ghc-flag-Wunsafe&gt;</b></dt> 
<dd>warn if the module being compiled is regarded to be unsafe. See Safe Haskell &lt;#safe-haskell&gt;</dd> 
<dt><b><b>-Wunsupported-calling-conventions</b> &lt;#ghc-flag-Wunsupported-calling-conventions&gt;</b></dt> 
<dd>warn about use of an unsupported calling convention</dd> 
<dt><b><b>-Wunsupported-llvm-version</b> &lt;#ghc-flag-Wunsupported-llvm-version&gt;</b></dt> 
<dd>Warn when using <b>-fllvm</b> &lt;#ghc-flag-fllvm&gt; with an unsupported version of LLVM.</dd> 
<dt><b><b>-Wunticked-promoted-constructors</b> &lt;#ghc-flag-Wunticked-promoted-constructors&gt;</b></dt> 
<dd>warn if promoted constructors are not ticked</dd> 
<dt><b><b>-Wunused-binds</b> &lt;#ghc-flag-Wunused-binds&gt;</b></dt> 
<dd>warn about bindings that are unused. Alias for <b>-Wunused-top-binds</b> &lt;#ghc-flag-Wunused-top-binds&gt;, <b>-Wunused-local-binds</b> &lt;#ghc-flag-Wunused-local-binds&gt; and <b>-Wunused-pattern-binds</b> &lt;#ghc-flag-Wunused-pattern-binds&gt;</dd> 
<dt><b><b>-Wunused-do-bind</b> &lt;#ghc-flag-Wunused-do-bind&gt;</b></dt> 
<dd>warn about do bindings that appear to throw away values of types other than <b>()</b></dd> 
<dt><b><b>-Wunused-foralls</b> &lt;#ghc-flag-Wunused-foralls&gt;</b></dt> 
<dd>warn about type variables in user-written <b>forall</b>\s that are unused</dd> 
<dt><b><b>-Wunused-imports</b> &lt;#ghc-flag-Wunused-imports&gt;</b></dt> 
<dd>warn about unnecessary imports</dd> 
<dt><b><b>-Wunused-local-binds</b> &lt;#ghc-flag-Wunused-local-binds&gt;</b></dt> 
<dd>warn about local bindings that are unused</dd> 
<dt><b><b>-Wunused-matches</b> &lt;#ghc-flag-Wunused-matches&gt;</b></dt> 
<dd>warn about variables in patterns that aren't used</dd> 
<dt><b><b>-Wunused-packages</b> &lt;#ghc-flag-Wunused-packages&gt;</b></dt> 
<dd>warn when package is requested on command line, but not needed.</dd> 
<dt><b><b>-Wunused-pattern-binds</b> &lt;#ghc-flag-Wunused-pattern-binds&gt;</b></dt> 
<dd>warn about pattern match bindings that are unused</dd> 
<dt><b><b>-Wunused-record-wildcards</b> &lt;#ghc-flag-Wunused-record-wildcards&gt;</b></dt> 
<dd>Warn about record wildcard matches when none of the bound variables are used.</dd> 
<dt><b><b>-Wunused-top-binds</b> &lt;#ghc-flag-Wunused-top-binds&gt;</b></dt> 
<dd>warn about top-level bindings that are unused</dd> 
<dt><b><b>-Wunused-type-patterns</b> &lt;#ghc-flag-Wunused-type-patterns&gt;</b></dt> 
<dd>warn about unused type variables which arise from patterns in in type family and data family instances</dd> 
<dt><b><b>-Wwarn</b> &lt;#ghc-flag-Wwarn&gt;</b></dt> 
<dd>make warnings non-fatal</dd> 
<dt><b><b>-Wwarnings-deprecations</b> &lt;#ghc-flag-Wwarnings-deprecations&gt;</b></dt> 
<dd>warn about uses of functions &amp; types that have DEPRECATED pragmas, or WARNING pragmas with the <b>deprecated</b> category. Alias for <b>-Wdeprecations</b> &lt;#ghc-flag-Wdeprecations&gt;.</dd> 
<dt><b><b>-Wwrong-do-bind</b> &lt;#ghc-flag-Wwrong-do-bind&gt;</b></dt> 
<dd>warn about do bindings that appear to throw away monadic values that you should have bound instead</dd> 
<dt><b><b>-Wx-⟨category⟩</b> &lt;#ghc-flag-Wx-category&gt;</b></dt> 
<dd>warn about uses of functions &amp; types that have WARNING pragmas with the given category</dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright 2015. The University Court of the University of Glasgow. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>&lt;https://www.haskell.org/ghc&gt; the GHC homepage</p> <h2>Author</h2>
<p>The GHC Team</p> <h2>Copyright</h2>
<p>2023, GHC Team</p>

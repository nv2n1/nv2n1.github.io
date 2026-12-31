---

title: "git-latexdiff(1)"
name: "git-latexdiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-latexdiff/"
description: "git-latexdiff – Call latexdiff on two Git revisions of a file"
---

<p>git-latexdiff – Call latexdiff on two Git revisions of a file</p> <h2>OPTIONS</h2> <pre>Usage: git latexdiff [options] OLD [NEW]
       git latexdiff [options] OLD --
       git latexdiff [options] -- OLD
Call latexdiff on two Git revisions of a file.
OLD and NEW are Git revision identifiers. NEW defaults to HEAD.
If &quot;--&quot; is used for NEW, then diff against the working directory.
Options:
    --help                this help message
    --help-examples       show examples of usage
    --main &lt;file&gt;         name of the main LaTeX, R Sweave,
                            or Emacs Org mode file.
                            The search for the only file containing 'documentclass'
                            will be attempted, if not specified.
                            For non-LaTeX files, a reasonable `prepare` command
                            will be used unless explicitly provided
    --no-view             don't display the resulting PDF file
    --latex               run latex instead of pdflatex
    --xelatex             run xelatex instead of pdflatex
    --lualatex            run lualatex instead of pdflatex
    --tectonic            run tectonic instead of pdflatex
    --bibtex, --bbl       display changes in the bibliography
                             (runs bibtex to generate *.bbl files and
                             include them in the source file using
                             latexpand --expand-bbl before computing
                             the diff)
    --biber               like --bibtex, but runs biber instead.
    --run-bibtex, -b      run bibtex as well as latex to generate the PDF file
                             (pdflatex,bibtex,pdflatex,pdflatex)
                          NOTE: --bibtex usually works better
    --run-biber           run BibLaTex-Biber as well as latex to generate the PDF file
                             (pdflatex,biber,pdflatex,pdflatex)
                          NOTE: --biber usually works better
    --view                view the resulting PDF file
                            (default if -o is not used)
    --pdf-viewer &lt;cmd&gt;    use &lt;cmd&gt; to view the PDF file (default: $PDFVIEWER)
    --no-cleanup          don't cleanup temp dir after running
    --no-flatten          don't call latexpand to flatten the document
    --cleanup MODE        Cleanup temporary files according to MODE:
                           - keeppdf (default): keep only the
                                  generated PDF file
                           - none: keep all temporary files
                                  (may eat your diskspace)
                           - all: erase all generated files.
                                  Problematic with --view when the
                                  viewer is e.g. evince, and doesn't
                                  like when the file being viewed is
                                  deleted.
    --latexmk             use latexmk
    --build-dir           use pdfs from specific build directory
    --latexopt            pass additional options to latex (e.g. -shell-escape)
    -o &lt;file&gt;, --output &lt;file&gt;
                          copy resulting PDF into &lt;file&gt; (usually ending with .pdf)
                          Implies &quot;--cleanup all&quot;
    --tmpdirprefix        where temporary directory will be created (default: /tmp).
                            Relative path will use repository root as a base
    --verbose, -v         give more verbose output
    --quiet               redirect output from subprocesses to log files
    --prepare &lt;cmd&gt;       run &lt;cmd&gt; before latexdiff (e.g. run make to generate
                             included files)
    --filter &lt;cmd&gt;        run &lt;cmd&gt; after latexdiff and before compilation
                             (e.g. to fix up latexdiff output)
    --ln-untracked        symlink uncommited files from the working directory
    --ln-untracked-dir &lt;dir&gt;
                          symlink subdirectory of uncommited files (relative to the main .tex file)
    --version             show git-latexdiff version.
    --subtree             checkout the tree at and below the main file
                             (enabled by default, disable with --whole-tree)
    --whole-tree          checkout the whole tree (contrast with --subtree)
    --ignore-latex-errors keep on going even if latex gives errors, so long as
                          a PDF file is produced
    --ignore-makefile     ignore the Makefile, build as though it doesn't exist
    -*                    other options are passed directly to latexdiff
    --latexpand OPT       pass option OPT to latexpand. Use multiple times like
                          --latexpand OPT1 --latexpand OPT2 to pass multiple options.
    --latexdiff-flatten   use --flatten from latexdiff instead of latexpand
    --early-exit-if-equal if two files are identical latexdiff will not be called and git-latexdiff exits gracefully.
                          This option works only if latexpand is used
Unrecognized options are passed unmodified to latexdiff.</pre> <h2>EXAMPLES</h2>
<p>Diff the previous revision with the latest commit:</p>
 <pre>git latexdiff HEAD^</pre> <p>Diff the latest commit with the working tree:</p>
 <pre>git latexdiff HEAD --</pre> <p>Diff latest commit with branch master:</p>
 <pre>git latexdiff master HEAD</pre> <p>Pass --type=CHANGEBAR to latexdiff to get changebars in the margins instead of red+trike/blue+underline diff:</p>
 <pre>git latexdiff --type=CHANGEBAR HEAD^</pre> <p>Use a specific latexdiff configuration file:</p>
 <pre>git latexdiff --config /path/to/file HEAD^</pre> <p>Add a \makeatletter statement to hopefuly fix some LaTeX compilation errors involving commands containing an @ character:</p>
 <pre>git latexdiff --latexpand --makeatletter HEAD^</pre>

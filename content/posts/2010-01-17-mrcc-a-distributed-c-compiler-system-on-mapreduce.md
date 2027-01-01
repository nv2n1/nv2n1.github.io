---
title: "mrcc: A Distributed C Compiler System on MapReduce"
date: 2010-01-17 07:18:29 +0000
modified: 2027-01-01 07:14:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [general-system-administration]
canonical: /mrcc-a-distributed-c-compiler-system-on-mapreduce/
url: /mrcc-a-distributed-c-compiler-system-on-mapreduce/
---

> **Historical Project, Revised Code (2010 / 2026):** `mrcc` began in January 2010 as a research project targeting Hadoop 0.20 MapReduce Streaming. While modern distributed builds have moved beyond Hadoop MapReduce, the C codebase on [GitHub (`zma/mrcc`)](https://github.com/zma/mrcc) was revised in December 2026 (`3abc5c8`) to add a CMake build with smoke tests, support modern Linux and macOS toolchains, eliminate shell injection via `fork`/`execvp`, fix crash and memory bugs, and properly propagate compiler exit statuses.

This post documents the design, implementation, revised code, and usage of **mrcc**, an open-source distributed C compiler system built on MapReduce.

## Modern context (as of January 2027)

Distributing C/C++ compilation in 2010 meant wiring a compiler front end into Hadoop Streaming and HDFS. Today, dedicated remote execution and caching tools handle the same problem with far less operational overhead:

- **Bazel Remote Execution:** The standard protocol for distributed builds and remote caching across large monorepos.
- **Buildbarn & Buildfarm:** Open-source implementations of the Remote Execution API.
- **sccache & ccache:** Shared compilation caches that avoid recompiling unchanged translation units across machines and CI runs.
- **distcc & Incredibuild:** Specialized C/C++ distributed compilation tools that are much simpler to deploy than a Hadoop cluster.

Even so, `mrcc` remains a useful architectural case study and a clean, working C reference for how to wrap a compiler front end and distribute independent compilation tasks over a MapReduce interface.

## Abstract

[mrcc](https://github.com/zma/mrcc) is an open-source compilation system that uses MapReduce to distribute C code compilation across servers in a cloud computing cluster. By default, `mrcc` targets Hadoop, and it can be ported to other MapReduce platforms, such as MRlite, by replacing only the platform interface (`src/netfsutils.c` and `src/mrutils.c`). The source code is publicly available on GitHub at [https://github.com/zma/mrcc](https://github.com/zma/mrcc).

## Introduction

Compiling a large project such as the Linux kernel can take a long time on a single machine. Because large C projects consist of many independent source files, those files can be compiled simultaneously. Parallel compilation across distributed servers accelerates the build, and this project implements that approach on top of MapReduce.

## Design and architecture

The `mrcc` system consists of one master server that drives the build and many slave servers that perform compilation work, as shown in Figure 1. The master and slaves correspond to the JobTracker and TaskTracker roles of the MapReduce system.

<img src="/files/2010/01/mrcc_f1.png" alt="Architecture diagram of mrcc showing master and slave nodes" decoding="async" />

Figure 1: The architecture of mrcc

`mrcc` runs as a front end to `cc` (or another compiler passed as the first argument). To build a project on the master server, pass `-jN` and `CC=mrcc` to `make`. `make` builds the dependency graph and spawns multiple `mrcc` instances whenever independent source files can be compiled in parallel.

`mrcc` first expands preprocessor options and scans compiler arguments to decide whether the invocation can safely run on MapReduce. To preserve correctness, only safe single-file compilation jobs are distributed; other tasks (such as linking or unsupported flag combinations) run locally on the master server.

For remote compilation, `mrcc` preprocesses the source file locally (inserting headers so slave nodes do not need matching headers or identical compiler front-end state), uploads the preprocessed `.i` file to the network file system (HDFS on Hadoop), and launches a map-only MapReduce job running `mrcc-map`. `mrcc-map` downloads the preprocessed source file from HDFS, compiles it with the local compiler on the slave, and uploads the resulting `.o` object file back to HDFS. After the MapReduce job finishes, `mrcc` on the master downloads the object file to the requested output path so `make` can proceed with dependent targets.

## Implementation

The codebase is organized into seven parts:

- Main client `mrcc`: `src/mrcc.c`, `src/compile.c`, `src/remote.c`, `src/safeguard.c`, `src/exec.c`
- MapReduce mapper `mrcc-map`: `src/mrcc-map.c`
- Compiler option processing: `src/args.c`
- Logging and environment configuration: `src/trace.c`, `src/traceenv.c`
- Network file system and MapReduce interface: `src/netfsutils.c`, `src/mrutils.c`
- Temporary file tracking and cleanup: `src/tempfile.c`, `src/cleanup.c`
- String, file path, and I/O utilities: `src/utils.c`, `src/files.c`, `src/io.c`, `src/stringutils.c`

The two core executables are `mrcc` and `mrcc-map`.

### mrcc (client)

Figure 2 shows the workflow of `mrcc` across five phases: invocation, starting local or remote compilation while preprocessing runs, completion of preprocessing, returning control to `make`, and final cleanup.

<img src="/files/2010/01/mrcc_f2.png" alt="Workflow diagram of mrcc preprocessing and remote compilation" decoding="async" />

Figure 2: Work flow of mrcc

When `mrcc` starts, it expands preprocessor options with `expand_preprocessor_options()`, creates a uniquely named temporary file with `make_tmpnam()` and registers it for cleanup, and scans arguments with `scan_args()` to determine the default output path and whether remote execution is safe. It then calls `cpp_maybe()` to fork a background process for preprocessing (unless the input is already preprocessed).

In `src/netfsutils.c`, `name_local_cpp_to_local_outfile()` and `name_local_cpp_to_local_outdir()` append `.o` and `.odir` to the preprocessed filename, while `name_local_to_fs()` prepends `fs_top_dir` (`"mrcc"`). For example, if the local preprocessed source file is `/tmp/mrcc_36994a30.i`, the corresponding HDFS paths are:

- Preprocessed input: `mrcc/tmp/mrcc_36994a30.i`
- Object output: `mrcc/tmp/mrcc_36994a30.i.o`
- MapReduce output directory: `mrcc/tmp/mrcc_36994a30.i.odir`

For remote builds, `compile_remote()` waits for preprocessing to finish, uploads the preprocessed file to HDFS, calls `call_mapper()` to rewrite the input and output paths in a copy of the compiler command line, and invokes `mr_exec()` in `src/mrutils.c` to launch the map-only Hadoop Streaming job (`-numReduceTasks 0`). When the job completes, `get_result_fs()` downloads the compiled object file to the master node.

Failure handling and exit statuses in the revised codebase follow these rules:

- **Preprocessing failure:** If local `cpp` fails, `compile_remote()` stops before uploading or submitting a MapReduce job, and `mrcc` returns `cpp`'s exit status directly without retrying locally (avoiding duplicate diagnostics).
- **Distribution failure:** If uploading to HDFS, launching Hadoop, or downloading the object file fails, `mrcc` falls back to local compilation unless `MRCC_FALLBACK=0` is set.
- **Compiler exit status:** `critique_status()` maps the child wait status to `mrcc`'s exit code (returning the compiler's own exit code, or `EXIT_COMPILER_CRASHED` / `104` if killed by a signal) so `make` stops on build errors.
- **Cleanup:** `atexit(cleanup_tempfiles)` (and signal handlers) removes both local temporary files and HDFS paths prefixed with `#` in the cleanup list unless `MRCC_SAVE_TEMPS=1` is set.

### mrcc-map (mapper)

`mrcc-map` is installed locally on every worker node so the mapper binary does not need to be shipped with each compilation job. Its workflow is shown in Figure 3.

<img src="/files/2010/01/mrcc_f31.png" alt="Workflow diagram of mrcc-map running on slave nodes" decoding="async" />

Figure 3: mrcc-map work flow

The mapper expects the following invocation (returning `EXIT_BAD_ARGUMENTS` if fewer than 4 arguments are supplied):

```text
mrcc-map CPP_FILE OUTPUT_FILE COMPILER [COMPILER_OPTIONS]
```

`mrcc-map` downloads `CPP_FILE` from HDFS with `get_file_fs()`, runs the local compiler directly via `run_command()` (`fork`/`execvp`, without invoking a shell), and uploads `OUTPUT_FILE` back to HDFS with `put_file_fs()`. If uploading the output file fails, it logs an error and sets `EXIT_PUT_OUT_FS_FAILED` (`125`); any nonzero error exits with `EXIT_MAPPER_FAILED` (`124`). Temporary local and HDFS files are registered for cleanup via `atexit(cleanup_tempfiles)`.

### Code revisions (December 2026)

The December 2026 revision in [`zma/mrcc` PR #1](https://github.com/zma/mrcc/pull/1) modernized the build and fixed several security and correctness issues from the original 2010 code:

- **Shell-free execution and quoting (CWE-78):** Replaced `system()` calls in `src/netfsutils.c`, `src/mrutils.c`, and `src/mrcc-map.c` with `run_command()` (`fork`/`execvp` in `src/exec.c`). Added `argv_to_shell_str()` in `src/args.c` to single-quote escape the `-mapper` string that Hadoop Streaming passes to a remote shell.
- **Exit status propagation:** Implemented `critique_status()` (previously stubbed to return `0`), initialized `status` in `main()` for already-preprocessed inputs, skipped MapReduce submission when local `cpp` fails, preserved Hadoop's exit status in `mr_exec()`, and added `EXIT_PUT_OUT_FS_FAILED` (`125`) in `mrcc-map`.
- **Stability and portability:** Fixed NULL dereferences (trailing `-o` in `mrcc`, too few arguments in `mrcc-map`, extensionless filenames in `get_basename_no_ext()`), an off-by-one overflow in `mrcc_job_summary_append()`, a file descriptor leak and uninitialized return in `copy_file_to_fd()`, an uninitialized return in `put_cpp_fs()`, silent download failures in `get_result_fs()`, and added `printf` format checking on log functions. Guarded bundled `vsnprintf`/`asprintf`/`strlcpy` replacements behind `HAVE_C99_VSNPRINTF`, `HAVE_ASPRINTF`, and `HAVE_STRLCPY` so both Linux and macOS build cleanly against fortified libc headers.
- **Modern build and CI:** Added `CMakeLists.txt` (with `-Wall -Wextra`, `-fstack-protector-strong`, `_FORTIFY_SOURCE=2` in optimized builds, `install()`, and `ctest` smoke tests) plus GitHub Actions CI on Linux and macOS while keeping the legacy `Makefile` working.

## Installation and configuration

### Install Hadoop

Install and start Hadoop on your cluster. For historical setup references matching the era `mrcc` was originally written for, see [Installing Hadoop 1.x](/hadoop-installation-tutorial/) and [Setting Up a Hadoop 2.x Cluster](/hadoop-installation-tutorial-hadoop-2-x/). For current releases, refer to the [Apache Hadoop documentation](https://hadoop.apache.org/docs/stable/).

### Configure cluster paths

Before compiling, update the hardcoded cluster paths in `src/netfsutils.c` and `src/mrutils.c` to match your Hadoop installation.

In `src/netfsutils.c`:

```c
// Hadoop client used to operate on the net fs
const char* hadoop_cmd = "/lhome/mr/hadoop-0.20.2/bin/hadoop";

// top dir of temp files in net fs
const char* fs_top_dir = "mrcc";
```

`hadoop_dfs()` invokes `hadoop_cmd` directly with `fork`/`execvp` (`dfs -put`, `dfs -get`, `dfs -rmr`) so filenames reach Hadoop verbatim without shell interpretation. This replaces the old `put_file_fs_cmd`, `get_file_fs_cmd`, `del_file_fs_cmd`, and `del_dir_fs_cmd` command strings.

In `src/mrutils.c`:

```c
// MapReduce operation command
const char* mr_exec_cmd_streaming_jar = "/lhome/mr/hadoop-0.20.2/contrib/streaming/hadoop-0.20.2-streaming.jar";
const char* mr_exec_cmd_mapper = "/usr/bin/mrcc-map";
```

`mr_exec()` reuses `hadoop_cmd` from `src/netfsutils.c` and passes the single-quote-escaped mapper command to Hadoop Streaming. Make sure `mr_exec_cmd_mapper` matches the installed path of `mrcc-map` on every worker node (`/usr/bin/mrcc-map` for `make install`, or `/usr/local/bin/mrcc-map` for a default CMake install).

### Build, test, and install

Clone the repository:

```bash
git clone https://github.com/zma/mrcc.git
cd mrcc
```

**With CMake (recommended, Linux and macOS):**

```bash
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
sudo cmake --install build
```

Out-of-source builds are enforced (`cmake .` in the source root is refused to protect the legacy `Makefile`). `ctest` runs three smoke tests (`mrcc-version`, `mrcc-map-version`, and `mrcc-local-compile`, which also verifies that a failing compile exits with the compiler's status). By default `CMAKE_INSTALL_PREFIX` is `/usr/local`; pass `-DCMAKE_INSTALL_PREFIX=/usr` to install into `/usr/bin` to match the default `mr_exec_cmd_mapper`.

**With the legacy Makefile (Linux and macOS):**

```bash
make
sudo make install
```

This installs `mrcc` and `mrcc-map` into `/usr/bin/`. Ensure `mrcc-map` is installed at the configured path on all worker nodes.

## How to use mrcc

### Compile a project with make

On the master node, invoke `make` with `-jN` and `CC=mrcc`:

```bash
make -j16 CC=mrcc
```

Set `N` near the number of CPU cores available across the cluster. You can also wrap a specific compiler directly (for example, `mrcc gcc -c hello.c -o hello.o`); if no compiler is specified, `mrcc` defaults to `cc`.

### Logging and environment variables

To enable detailed logging in the shell where `mrcc` runs, source the helper script:

```bash
. docs/mrcc.export
```

Or export the variables directly:

```bash
export MRCC_LOG=./mrcc.log
export MRCC_VERBOSE=1
```

Supported environment variables:

| Variable | Default | Purpose |
| --- | --- | --- |
| `MRCC_LOG` | unset (`stderr`) | Path to a log file; enables `INFO` level and above when set (otherwise logs warnings only). |
| `MRCC_VERBOSE` | `0` | Set to `1` to enable `DEBUG`-level tracing. |
| `MRCC_FALLBACK` | `1` | Set to `0` to disable falling back to local compilation when remote execution fails. |
| `MRCC_SAVE_TEMPS` | `0` | Set to `1` to keep local and HDFS temporary files for debugging. |
| `TMPDIR` | `/tmp` | Directory used for temporary preprocessed source files. |

## Evaluation

For evaluation experiments and results, please refer to the paper:

**Z. Ma** and L. Gu. *The Limitation of MapReduce: A Probing Case and a Lightweight Solution*. In Proc. of the 1st Intl. Conf. on Cloud Computing, GRIDs, and Virtualization (CLOUD COMPUTING 2010), Nov. 21-26, 2010, Lisbon, Portugal. ([PDF](https://www.ericzma.com/homepage/publication/ma2010mrlite.pdf))

## Related work

GNU `make` can execute many commands simultaneously using the `-j` option, but only on the local machine. `mrcc` builds on that feature and distributes the resulting compilation commands across servers using MapReduce.

`distcc` distributes compilation of C/C++/Objective-C code across machines on a network. It runs a daemon on every worker node, and the client coordinates load balancing and failure handling. `distcc` is simple to set up and fast on small clusters, whereas MapReduce handles scheduling and fault tolerance across large, shared clusters.

## References

- Dean, J. and Ghemawat, S. 2004. MapReduce: Simplified Data Processing on Large Clusters. In Proceedings of the 6th Symposium on Operating Systems Design and Implementation (OSDI 2004), San Francisco, CA, December 6-8, 2004.
- mrcc source repository on GitHub: [https://github.com/zma/mrcc](https://github.com/zma/mrcc)
- Apache Hadoop project: [https://hadoop.apache.org/](https://hadoop.apache.org/)
- Apache Hadoop releases: [https://hadoop.apache.org/releases.html](https://hadoop.apache.org/releases.html)
- Linux kernel: [https://www.kernel.org/](https://www.kernel.org/)
- distcc project: [https://github.com/distcc/distcc](https://github.com/distcc/distcc)
- GNU Make: [https://www.gnu.org/software/make/](https://www.gnu.org/software/make/)
- Zhiqiang Ma and Lin Gu. *The Limitation of MapReduce: A Probing Case and a Lightweight Solution*. In Proc. of the 1st Intl. Conf. on Cloud Computing, GRIDs, and Virtualization (CLOUD COMPUTING 2010), Nov. 21-26, 2010, Lisbon, Portugal.

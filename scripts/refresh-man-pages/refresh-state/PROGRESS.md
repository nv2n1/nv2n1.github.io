---
title: "Man page refresh progress"
url: "/man-refresh-progress/"
description: "Tracks bulk man-page regeneration batches driven by scripts/refresh-man-pages/refresh_all.py."
layout: post
---

# Man page refresh progress

Each bulk batch refreshes up to 100 already-installed pages via
`scripts/refresh-man-pages/refresh_all.py` and records its completed
`<section>:<name>` specs in `bulk-NNN.state`. To continue a refresh:

    cat scripts/refresh-man-pages/refresh-state/bulk-*.state > /tmp/man-refresh.state
    python3 scripts/refresh-man-pages/refresh_all.py run \
      --max-changed 100 --state-file /tmp/man-refresh.state --resume --json

| Batch | PR | Pages | First page | Last page | Date | State |
|-------|----|-------|------------|-----------|------|-------|
| 1 | [#187](https://github.com/nv2n1/nv2n1.github.io/pull/187) | 16 | open(2) | close_range(2) | 2026-12-20 | (pre-tool) |
| 2 | [#189](https://github.com/nv2n1/nv2n1.github.io/pull/189) | 10 | ssh(1) | close_range(2) | 2026-12-20 | (pre-tool) |
| 3 | [#190](https://github.com/nv2n1/nv2n1.github.io/pull/190) | 20 | cat(1) | mount(8) | 2026-12-21 | (pre-tool) |
| 4 | [#193](https://github.com/nv2n1/nv2n1.github.io/pull/193) | 50 | alias(1) | cvtsudoers(1) | 2026-12-21 | (pre-tool) |
| 5 | [#194](https://github.com/nv2n1/nv2n1.github.io/pull/194) | 104 | addr2line(1) | lsb_release(1) | 2026-12-21 | [bulk-001.state](bulk-001.state) |
| 6 | [#195](https://github.com/nv2n1/nv2n1.github.io/pull/195) | 100 | lscpu(1) | sha384sum(1) | 2026-12-21 | [bulk-002.state](bulk-002.state) |
| 7 | [#196](https://github.com/nv2n1/nv2n1.github.io/pull/196) | 98 | sha512sum(1) | wget(1) | 2026-12-21 | [bulk-003.state](bulk-003.state) |
| 8 | [#197](https://github.com/nv2n1/nv2n1.github.io/pull/197) | 99 | whatis(1) | free_hugepages(2) | 2026-12-21 | [bulk-004.state](bulk-004.state) |
| 9 | [#198](https://github.com/nv2n1/nv2n1.github.io/pull/198) | 99 | fremovexattr(2) | linkat(2) | 2026-12-21 | [bulk-005.state](bulk-005.state) |
| 10 | [#199](https://github.com/nv2n1/nv2n1.github.io/pull/199) | 100 | listen(2) | process_vm_writev(2) | 2026-12-21 | [bulk-006.state](bulk-006.state) |
| 11 | [#200](https://github.com/nv2n1/nv2n1.github.io/pull/200) | 100 | prof(2) | setreuid32(2) | 2026-12-21 | [bulk-007.state](bulk-007.state) |
| 12 | [#201](https://github.com/nv2n1/nv2n1.github.io/pull/201) | 98 | setrlimit(2) | a64l(3) | 2026-12-21 | [bulk-008.state](bulk-008.state) |
| 13 | [#202](https://github.com/nv2n1/nv2n1.github.io/pull/202) | 100 | abort(3) | cacosl(3) | 2026-12-21 | [bulk-009.state](bulk-009.state) |
| 14 | [#203](https://github.com/nv2n1/nv2n1.github.io/pull/203) | 100 | calloc(3) | clog2(3) | 2026-12-21 | [bulk-010.state](bulk-010.state) |
| 15 | [#204](https://github.com/nv2n1/nv2n1.github.io/pull/204) | 100 | clog2f(3) | dprintf(3) | 2026-12-21 | [bulk-011.state](bulk-011.state) |
| 16 | [#205](https://github.com/nv2n1/nv2n1.github.io/pull/205) | 100 | drand48(3) | fdimf(3) | 2026-12-21 | [bulk-012.state](bulk-012.state) |
| 17 | [#206](https://github.com/nv2n1/nv2n1.github.io/pull/206) | 99 | fdiml(3) | fsetpos(3) | 2026-12-21 | [bulk-013.state](bulk-013.state) |
| 18 | [#207](https://github.com/nv2n1/nv2n1.github.io/pull/207) | 100 | fstatvfs(3) | getprotobynumber_r(3) | 2026-12-21 | [bulk-014.state](bulk-014.state) |
| 19 | [#208](https://github.com/nv2n1/nv2n1.github.io/pull/208) | 100 | getprotoent(3) | imaxdiv(3) | 2026-12-21 | [bulk-015.state](bulk-015.state) |
| 20 | [#209](https://github.com/nv2n1/nv2n1.github.io/pull/209) | 100 | imaxdiv_t(3) | key_setsecret(3) | 2026-12-21 | [bulk-016.state](bulk-016.state) |
| 21 | [#210](https://github.com/nv2n1/nv2n1.github.io/pull/210) | 99 | killpg(3) | mbrlen(3) | 2026-12-21 | [bulk-017.state](bulk-017.state) |
| 22 | [#211](https://github.com/nv2n1/nv2n1.github.io/pull/211) | 100 | mbrtowc(3) | posix_fallocate(3) | 2026-12-21 | [bulk-018.state](bulk-018.state) |
| 23 | [#212](https://github.com/nv2n1/nv2n1.github.io/pull/212) | 101 | posix_madvise(3) | putspent(3) | 2026-12-21 | [bulk-019.state](bulk-019.state) |
| 24 | [#213](https://github.com/nv2n1/nv2n1.github.io/pull/213) | 101 | pututline(3) | sem_destroy(3) | 2026-12-21 | [bulk-020.state](bulk-020.state) |
| 25 | [#214](https://github.com/nv2n1/nv2n1.github.io/pull/214) | 100 | sem_getvalue(3) | slist_remove(3) | 2026-12-21 | [bulk-021.state](bulk-021.state) |
| 26 | [#215](https://github.com/nv2n1/nv2n1.github.io/pull/215) | 100 | slist_remove_head(3) | svc_getreq(3) | 2026-12-21 | [bulk-022.state](bulk-022.state) |
| 27 | [#216](https://github.com/nv2n1/nv2n1.github.io/pull/216) | 100 | svc_getreqset(3) | truncf(3) | 2026-12-21 | [bulk-023.state](bulk-023.state) |
| 28 | [#217](https://github.com/nv2n1/nv2n1.github.io/pull/217) | 100 | truncl(3) | wordfree(3) | 2026-12-21 | [bulk-024.state](bulk-024.state) |
| 29 | [#218](https://github.com/nv2n1/nv2n1.github.io/pull/218) | 100 | wprintf(3) | core(5) | 2026-12-21 | [bulk-025.state](bulk-025.state) |
| 30 | [#219](https://github.com/nv2n1/nv2n1.github.io/pull/219) | 102 | dir_colors(5) | iso-8859-6(7) | 2026-12-21 | [bulk-026.state](bulk-026.state) |
| 31 | [#220](https://github.com/nv2n1/nv2n1.github.io/pull/220) | 100 | iso-8859-7(7) | time(7) | 2026-12-21 | [bulk-027.state](bulk-027.state) |
| 32 | [#221](https://github.com/nv2n1/nv2n1.github.io/pull/221) | 100 | time_namespaces(7) | ip-vrf(8) | 2026-12-21 | [bulk-028.state](bulk-028.state) |
| 33 | [#222](https://github.com/nv2n1/nv2n1.github.io/pull/222) | 100 | ip-xfrm(8) | tc(8) | 2026-12-21 | [bulk-029.state](bulk-029.state) |
| 34 | [#223](https://github.com/nv2n1/nv2n1.github.io/pull/223) | 75 | tc-bpf(8) | zramctl(8) | 2026-12-21 | [bulk-030.state](bulk-030.state) |
| 35 | [#224](https://github.com/nv2n1/nv2n1.github.io/pull/224) | 22 | admin(1) | getino(1) | 2026-12-21 | [bulk-031.state](bulk-031.state) |
| 36 | [#225](https://github.com/nv2n1/nv2n1.github.io/pull/225) | 60 | gprofng-archive(1) | FS_IOC_GETFSMAP(2) | 2026-12-21 | [bulk-032.state](bulk-032.state) |
| 37 | [#226](https://github.com/nv2n1/nv2n1.github.io/pull/226) | 100 | F_ADD_SEALS(2) | IPV6_V6ONLY(2) | 2026-12-21 | [bulk-033.state](bulk-033.state) |
| 38 | [#227](https://github.com/nv2n1/nv2n1.github.io/pull/227) | 100 | IP_ROUTER_ALERT(2) | PR_GET_TSC(2) | 2026-12-21 | [bulk-034.state](bulk-034.state) |
| 39 | [#228](https://github.com/nv2n1/nv2n1.github.io/pull/228) | 100 | PR_GET_UNALIGN(2) | TIOCGPTPEER(2) | 2026-12-21 | [bulk-035.state](bulk-035.state) |
| 40 | [#229](https://github.com/nv2n1/nv2n1.github.io/pull/229) | 100 | __clone2(2) | PA_DOUBLE(3) | 2026-12-21 | [bulk-036.state](bulk-036.state) |
| 41 | [#230](https://github.com/nv2n1/nv2n1.github.io/pull/230) | 97 | circo(1) | graphviz(7) | 2026-12-21 | [bulk-037.state](bulk-037.state) |
| 42 | [#231](https://github.com/nv2n1/nv2n1.github.io/pull/231) | 100 | Date::Language::English(3) | Mail::Send(3) | 2026-12-21 | [bulk-038.state](bulk-038.state) |
| 43 | [#232](https://github.com/nv2n1/nv2n1.github.io/pull/232) | 100 | __after_morecore_hook(3) | WWW::RobotRules(3) | 2026-12-21 | [bulk-039.state](bulk-039.state) |
| 44 | [#233](https://github.com/nv2n1/nv2n1.github.io/pull/233) | 100 | __setfpucw(3) | mknod(3) | 2026-12-23 | [bulk-040.state](bulk-040.state) |
| 45 | [#235](https://github.com/nv2n1/nv2n1.github.io/pull/235) | 100 | mlockall(3) | pthread_barrierattr_setpshared(3) | 2026-12-23 | [bulk-041.state](bulk-041.state) |
| 46 | [#236](https://github.com/nv2n1/nv2n1.github.io/pull/236) | 100 | pthread_cond_broadcast(3) | shutdown(3) | 2026-12-23 | [bulk-042.state](bulk-042.state) |
| 47 | [#238](https://github.com/nv2n1/nv2n1.github.io/pull/238) | 21 | sigaction(3) | static_assert(3) | 2026-12-23 | [bulk-043.state](bulk-043.state) |

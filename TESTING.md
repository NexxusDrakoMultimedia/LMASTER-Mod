<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# Testing the LMASTER Mod

What still needs a person playing the game in PCSX2, edition by
edition. The tools prove each patch writes the right bytes, but not that
the game does what we think with them. Anyone with the game and PCSX2
can help, and no code is needed.

This list is for **LMASTER Mod 0.9.0**, built from LMAST-Reverse commit
[`cf4c73c`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740).
Its checks come from that commit's own
[`TESTING.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740/TESTING.md)
and [`TODO.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740/TODO.md),
and the status column of its
[`LMASTER_MOD.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740/DOC/LMASTER_MOD.md#status).
The mod's code and its full test history live there; this file picks out
what the four editions players download still need.

## How to take part

1. **Pick a check** below, in the edition you play. Each check says how
   long it takes:
   - *Short*: one match or a few screens.
   - *Season*: part of a season or more.
   - *Career*: several seasons.

   The checks marked **New in 0.9.0** matter most: nobody has played
   them yet. `TESTING.html` in the release zip has the same checks as a
   sheet you tick in your browser, which writes the report for you.
2. **Patch your disc** as the [README](README.md) shows. Use a separate
   memory card for testing, so a test can't touch a career you care
   about. Saves aren't guaranteed to work from one version to the next:
   back up any save you care about before loading it, and until 1.0.0
   don't get too attached to an LMASTER career.
3. **Play it** and note what you see. A screenshot (F8 in PCSX2) helps.
   For anything about numbers or computer clubs, a save state is best:
   the exact values can be read from it. Take it during a match against
   the computer club you're checking, and say which club and season it
   was.
4. **Report it**: open an
   [issue](https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/issues)
   or post on the [LMAST/SFCC English Fan
   Discord](https://discord.gg/7DNrGye9TZ). "It didn't work" is a result
   too: say what showed instead. You can copy this into your report:

   ```text
   Check:      (the check's name from TESTING.md)
   Edition:    Lite / Classic / Full / Max
   Version:    0.9.0
   Disc:       European / Japanese
   Date:       YYYY-MM-DD
   Language:   English / French / German / Italian / Spanish / Japanese
   What I did:
   What I saw:
   Screenshots or save state:
   ```

A confirmed check goes into LMAST-Reverse's docs as "Tested in PCSX2",
with who saw it and the date, and comes off this list at the next
release; the CHANGELOG then drops its *(needs extra testing)* mark. If
you'd like your name in [CONTRIBUTORS.md](CONTRIBUTORS.md), tell us the
name to use.

## All four editions (Lite, Classic, Full and Max)

### New in 0.9.0

- [ ] *Career.* **The credits roll after a real ending.** Win the 1st
      Division or the Champions League and watch the roll: after SEGA's
      credits it should go on to "LMAST Reverse", the contributors,
      "LMASTER Special Thanks" and the Ko-fi supporters, then end as
      before. Say which language you played in. (The lines are seen
      through a test menu.)
- [ ] *Short.* **Leftover English in French, German, Italian and
      Spanish.** In those languages, look at the exhibition match and the
      custom league and cup names (Liga mit 4 Teams and so on), and in
      German the Golden Club Cup and the club world cups. Say if any text
      the mod adds still shows in English (the intro screens and the
      credits roll's headings stay English).

### From earlier versions

- [ ] *Short.* **Attack patterns.** Play a few matches against computer
      clubs. Match setup should never hang, and say if a club seems to
      repeat the same attacking move over and over. (One match was
      watched.)
- [ ] *Short.* **Kit suppliers' fees in whole £20,000s.** On the Sponsor
      screen, every kit supplier's fee should end in a whole £20,000
      (€30,000 in euros). Main sponsors and sub-sponsors are seen.
- [ ] *Short.* **A youth candidate's second comment.** At the youth
      academy, a candidate's second line should speak of his charisma,
      and agree with the first. Say which language you played in: one
      German line was wrong in the original game, so German is the most
      useful.
- [ ] *Short.* **Computer clubs no longer tire all season.** Load a
      career save from spring (March to June), or play one to spring.
      Open a few computer clubs' players' details (from the Information
      screens or a match preview). On the original disc many show
      "fatigued", or "Seriously fatigued". Now none should show
      "Seriously fatigued". (Max keeps them fresher still, and that is
      seen.)
- [ ] *Short.* **The coach's training plan, man-marking.** Hire or keep a
      coach whose training policy is man-marking, open the Training
      screen and let the coach make the plan: it should show covering,
      pressing, speed and stamina. (The condition policy's plan is seen.)
- [ ] *Season.* **Computer managers' match policy.** When a computer
      club is behind or ahead late in a match, watch its tactic changes
      and substitutions. A manager who "acts boldly" should change more
      and take more players off than one who "rarely changes". Hard to
      judge by eye: say what you noticed, and which club it was.
- [ ] *Short.* **The crest editor's three fixed samples.** In the club
      editor's crest screen, pick samples 21, 23 and 24 (counting the
      first as 1) and step through the second layer's choices. Each
      should show a whole picture, with no blank or missing choices.
- [ ] *Short.* **The "two months" and "nine months" injury lines.** When
      one of your players has a long injury, his condition line should
      read "two months" or "nine months" where it fits. Check in each
      language you play in.
- [ ] *Career.* **The salesman's boots and headphones.** In a career from
      season 8, when the salesman visits: the Lead-Spike Boots should
      raise kick strength, tackle and contact strength, and the Football
      Theory Headphones the mental abilities, as their text says.
- [ ] *Season.* **PR events and the economy.** A PR event booked in a
      boom should succeed more often than in an average economy; in the
      original, a boom gave no bonus and an average economy took 10% off.
- [ ] *Short.* **The title banner.** The title screen shows "LMASTER
      MOD" over the version and the edition's name in a navy and gold box
      at the top left. Seen in English and German; look on a Classic
      disc (it should read Classic), and in French, Spanish or Italian.
- [ ] *Career.* **The moving advert board at the last ground.** In a
      career with the moving board bought and a level-4 stadium, the
      rotating electric boards show at home games, and buying the LCD
      board replaces them; a computer club's level-4 ground shows the
      plain boards, not LCD. The board shop may also refuse the moving
      board at level 4: say what it does.

These can't easily be seen in the game, so a report is welcome if one
happens to show:

- **Long injuries** (the 18-month type) never start as short as a light
  knock.
- **Injuries to players aged 35 and over at full tiredness** look like
  other heavy injuries.
- **Overseas popularity** no longer jumps tenfold in one region (it
  depends on a hidden player rank).
- **A European Club Cup exit in the last 16** earns popularity (the
  points are hidden).

## Lite and Classic: your saves

### From earlier versions

These matter most for Classic, whose saves nobody has tried on the
original disc yet. Use a separate memory card, and back it up first.

- [ ] *Short.* **A Classic save on the original disc.** Start or play a
      Classic career, save it, then load it on the original disc and play
      on a few weeks, past a month's end if you can. Save again, and load
      it back on Classic. Nothing should go wrong either way.
- [ ] *Short.* **An original save on Classic.** Load a career from the
      original game (mid-season is best) on a Classic disc and play on a
      few weeks. Say what changed: the names, grounds and kits should
      switch to the real ones.
- [ ] *Short.* **A Lite save on the original disc.** As above, a Lite
      career saved, loaded and played on the original disc, and back.
- [ ] *Short.* **Camp Nou on Classic** shows 110,000, as in the original
      game (Full and Max make the Special stadium 100,000).

## Classic, Full and Max

### New in 0.9.0

- [ ] *Short.* **Legends for imported players** (European disc). You
      need a *Virtua Pro Football* save on the memory card with an edit
      player named as a legend (for example "beckenbauer"), of the
      legend's nation and in his position group (the list is in
      [LEGENDS.md](LEGENDS.md)). At a year start with no edit player in
      your club, take the offer, answer Yes to loading a VPF player and
      load him. He should join with the legend's abilities, height,
      weight and skills, and keep his VPF name and looks. Load a player
      who matches no legend too: he should come in as before. Say which
      player you loaded and what his page showed.
- [ ] *Short.* **The player editor in French, German, Italian and
      Spanish.** While in the editor, say if a label reads badly, still
      says "dummy" or runs past its box. The translations are drafts. Also
      look at the player's comments (a weak short pass, a fast sprint) in
      his profile.

### From earlier versions

- [ ] *Short.* **Modern badges in each language.** Look at the position,
      staff, captain and set-piece badges and the shirt numbers in the
      squad lists, a player's detail page and the match tactics screen,
      in French, German, Italian and Spanish: the letters should read
      right and sit inside their boxes, and the Italian TQ should read
      TQ. (English is seen: the shirt numbers, the detail page's
      positions with a forward as FW, and the squad, transfer, scout and
      tactics lists.)
- [ ] *Short.* **Modern badges on Classic.** A Classic career saves and
      loads on the original disc and back (the badges store nothing in a
      save).
- [ ] *Short.* **Money up to 12 digits** on the screens other than the
      Club House (seen there): the finances, transfer and sponsor
      screens. Large amounts should show whole, with nothing overlapping.
- [ ] *Career.* **Sponsor eras.** Over two or three seasons, watch a few
      sponsors' "Operation" line on the Sponsor screen: every three
      seasons each one may move a step better or worse. The descriptions
      no longer talk about how the company is doing.
- [ ] *Short.* **Bigger grounds show bigger sponsors.** Compare the
      advert boards at a big ground (a top club's) with a small one's: the
      big ground should show big companies, and the small one small
      companies. The rival's BIG-BANG boards should only show at its own
      ground.
- [ ] *Short.* **The adidas board** at every ground shows the original
      adidas picture, with no other logo over it.
- [ ] *Short.* **The player editor with VPF Import on.** Set VPF Import
      to On in the game settings. With no edited player in your club, at
      a year start (week 1, July; you must be in the top division or past
      your first two seasons) the game should offer to make a player.
      Try it with and without a Virtua Pro Football save on the memory
      card: "Yes" to the editor's first question should load a VPF
      player, and "No" should build one from scratch. Play from a
      memory-card save, not a save state: a state taken in or near the
      editor glitches the player. (With VPF Import off it is tested.)
- [ ] *Short.* **The player editor's English.** While in the editor, say
      if any label reads "dummy", or runs past its box (look at
      "Commentary", and the sleeves' "Auto", "Short" and "Long").
- [ ] *Short.* **The commentator says your player's name.** Pick a
      spoken name in the editor, play a match and listen. 252 of the
      2,077 names were checked by ear; if the commentator says a name
      differently from how the list spells it, tell us both.
- [ ] *Short.* **Legends.** Build a player named after a legend in the
      list (for example "franz beckenbauer" as a defender for Germany)
      and say whether he gets the legend's abilities.
- [ ] *Career.* **Sponsors follow the world ranking.** Play past the end
      of your first season. Find a computer club that moved far up or
      down the world ranking (Information, All Clubs Ranking). Its main
      sponsor should now suit its new place: a club near the top carries
      a big name. A save state in a match against it lets us read the
      exact sponsor.
- [ ] *Short.* **The real names in French, German, Italian or Spanish.**
      The news and rules texts that name a competition are hand-edited
      in those languages and haven't been seen in the game.
- [ ] *Season.* **Computer clubs' sponsors and kit makers.** Every club
      shows a main sponsor and a supplier logo on its kit, each logo
      real and none blank, broken or oversized, two clubs differing, and
      the sponsors changing after a season. Seen on Real Betis, the
      English, Australian and New Zealand clubs and England's national
      team. Still to check: the other leagues, and the Italian, Spanish
      and Dutch clubs (Milan, Barcelona, Ajax and some smaller ones),
      whose kits are generated in the club's colours: say which look
      wrong (colours or pattern) and what they should be. Your own
      club's and the rival's sponsors stay the game's own (the Sponsor
      screen, and the rival's kit in a match).
- [ ] *Career.* **Club eras: managers.** Play a season and into the next
      two. A computer club changes manager every three seasons, a third
      of the clubs each year (the first changes come in 2007-08, 2008-09
      and 2009-10), and the new manager's formations and tactics show in
      the club's play. Your club, the rival and the national teams keep
      their own. A manager is shown nowhere in the game, so the best
      evidence is a save state taken in a match against a computer club:
      say the club and the season. A whole season also has to play with
      no freeze, and save and load once.
- [ ] *Career.* **Club eras: kits.** When a club changes era it wears a
      new kit maker's design with new away colours, the shirt and shorts
      numbers and the emblems show against the colours they sit on, and
      the supplier logo on the shirt belongs to the kit maker whose
      design it is. Check a club that hasn't changed yet as the control,
      and a club after its second or third change. Say which kits look
      wrong.
- [ ] *Short.* **Keeper kits and the club-creation presets.** One of the
      114 clubs with generated kits (Milan, Barcelona, Ajax and others)
      shows proper home and away keeper kits in a match, and creating a
      club starts from kits that show the shirt number and an emblem.

## Full and Max

### From earlier versions

- [ ] *Short, then Career.* **The Easter egg sponsors.** Nexxus Drako
      Gaming may be offered to a small club, and Nexxus Drako Multimedia
      to a big one (on Max, your world position decides). When one is
      offered, check its name, description, fee, category (Game for
      Gaming, Publication for Multimedia), logo and discount line on the
      Sponsor screen. Sign it, and check the discount itself
      (Multimedia: an audio room; Gaming: setting up a club base in
      Oceania), and that the career saves and loads past a year end.
      (Gaming's logo on your kit and both boards at your ground are
      seen.)
- [ ] *Season.* **The lower cups' brackets.** In a German career, play
      from December to April. The German Club Cup's bracket should read
      as a tree, with each round on its own row, through to its final and
      the round names on the end of tournament screen. Another nation's
      lower cup the same way. Start a new career for this.
- [ ] *Career.* **The salesman's special training coach.** In a career
      from season 8, when the coach visits: hire him, and check that his
      "worked wonders" follow-up comes, then the "has waned" message a
      month (8 turns) after it. Your players' attack patterns should be
      boosted in between.
- [ ] *Season.* **A harsher end.** Finishing last in the second
      division ends the game after that one season.
- [ ] *Short.* **The third tier's text in French, German, Italian or
      Spanish** (the English is tested): the advisor's introduction, the
      Game Over help, the 2nd German League's rules screen and its
      season-start news.
- [ ] *Short.* **Full's own save folders.** A Full career saves to
      `BESLES-54151-F000` and its VS data to `-V000` (Max's `-M` folder
      is tested).
- [ ] *Career.* **The Special stadium late in a career**: it holds
      100,000, and fills when sold out.
- [ ] *Career.* **The third tier's clubs in the eras.** A third-tier club
      (the playoff clubs of the hidden tier) changes manager and kit
      like the rest, after its second change too.
- [ ] *Season.* **Fairer fixtures further on.** On the Schedule screen,
      an English second-division club's home and away games alternate
      through a whole season (the first 16 games are seen), and so do
      another rebuilt league's (a 22-club league, or VS). A German
      season isn't enough: its leagues aren't among the rebuilt ones.

## Max only

### New in 0.9.0

- [ ] *Season.* **An off year costs reputation.** Reputation is hidden,
      so save states tell us most: one before and one after a loss, and
      one before and one after a year end. When your club falls, the
      rival's "World-class" (or better) text on its Information screen
      should stay.
- [ ] *Career.* **Promoted clubs hold on better.** Just after a year end,
      the bottom clubs of the first division of one of the six nations
      highest in the UEFA ranking should show a higher standing on their
      Information screen than on the original disc. Over a few seasons,
      note how often a promoted club goes straight back down.
- [ ] *Career.* **Players reach their full potential.** A young player
      trained for a season or two should keep improving past where the
      original game stops him, and a rapid improvement can take an
      ability past his ceiling. Save states before and after a training
      week help. Late in a career, the top clubs should play noticeably
      stronger than on the original disc.
- [ ] *Career.* **Sponsor offers by your world rank.** In the first
      season, before your club has a world position, the offers should
      look like the original game's. After the first year end, note your
      world position (World Ranking screen) and the sponsors offered: a
      higher place should bring more of the dearer sponsors,
      sub-sponsors as well. Over a few offers, the same sponsors should
      not keep coming back in the same order.
- [ ] *Career.* **Your world rank in place of your reputation.** In the
      first season the scouts and the Transfer List should find what the
      original game finds. Once your club has a world position, a club
      high in the ranking should find stars through its scouts while its
      reputation is still low, and be able to talk to them (a star from
      the rival refuses for your first ten seasons, and so does one from
      a club with under 20 players). A club in the top 105 should get
      the PR events' top-club bonus.
- [ ] *Career.* **The stars on the Transfer List.** For a club among the
      biggest (world positions 1 to 83), the best free agents, the stars
      out of contract in the news, should show on the Transfer List and
      can be signed: say whether the list of 30 shows them often enough.
      A new small club should see only modest players.

### From earlier versions

- [ ] *Season.* **Long injuries twice as common**, mostly for tired
      players: over a season, rotate one squad and run another into the
      ground, and compare.
- [ ] *Short.* **Overseas bases**: investing in a base and its upkeep
      should cost twice as much as on the original disc (setting one up
      is seen at twice the cost). Give the figures if you can.
- [ ] *Short.* **Transfer fees by player rank.** On the Post Player
      screen the estimate for a player of the lowest ranks (0 to 5) is
      the original game's, and for ranks 6 to 11 about 1.5 times it: an
      18-year-old of rank 10 that showed £12.3M in 0.5.1 should show
      about £6.2M, in the same career and week. Fees above £120M, up to
      about £246M for the very best player at a top club, also need a
      look, and whether the transfer screens show them correctly.
- [ ] *Season.* **The fanbase's crowds and TV offers**: a big fanbase
      brings bigger crowds and TV offers than a small one, and sells
      more merchandise at the top of the scale (lower merchandise income
      for a small fanbase is tested).
- [ ] *Short.* **Tours three times as dear**: a tour to a region where
      your club is little known about breaks even. (Camps at twice the
      cost are seen.)
- [ ] *Season.* **Reputation after a season.** Your club's reputation
      grows half as fast from a league finish (a win's half is tested).
      It is hidden, and the world ranking follows points from final
      places instead, so a save state from just before and just after a
      season's end tells us most.

## The Japanese release

New in 0.9.0: patches for the Japanese release, *Pro Soccer
Club o Tsukurou! Europe Championship* (see the README's [Japanese
release](README.md#the-japanese-release)). Each edition makes the same
changes there as on the European disc, so every check above applies to
it too. Only one has been tried in the game on the Japanese disc so far:
Full's third tier boots, starts a career, reaches the opening playoffs
with the same teams as on the European disc, and saves and loads
(Nexxus's report, 2026-11-12). The checks below are for the Japanese
disc only. They come from LMAST-Reverse at commit
[`cf4c73c`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740/TESTING.md#the-japanese-release).
You don't need to read Japanese for any of them except the last.

- [ ] *Season.* **A career past the opening playoffs (Max).** Start a
      career, play through the playoffs into the first season and a few
      weeks of it, then save and load. Report anything that freezes,
      garbles or looks wrong, with a save state if you can.
- [ ] *Short.* **The title banner (every edition).** On the title
      screen: "LMASTER MOD" over the version and edition, in a navy and
      gold box in the sky at the top left, readable, with the logo, the
      menu and the stadium as before. Say whether the box moves or
      flashes during the opening zoom, and whether its colours look
      right.
- [ ] *Short.* **The intro screens and the credits (every edition).**
      The screens before the title should name the LMASTER Mod, in
      English, with the original SEGA logo screen kept. The credits roll
      after an ending should list LMAST-Reverse's contributors after the
      original credits.
- [ ] *Short.* **The modern font (Classic, Full and Max).** Look at the
      title menu, a few menus of a career and a match: the kana and kanji
      in the new, thinner face, the letters and numbers in Roboto
      Condensed, nothing cut off at the edge and no stray dots beside the
      letters. Say if a sign looks wrong (the euro and pound signs, the
      voiced half-width katakana).
- [ ] *Short.* **Modern badges (Classic, Full and Max).** On a player's
      detail page and a squad list: SB, OM and CAP in the new letters, and
      the detailed position badges as on the European disc.
- [ ] *Short.* **The real names in katakana (Classic, Full and Max).**
      Look at the club names in the league table, the schedule and your
      own club, a ground's name and the competitions' names: the new
      names should show and fit, with no garbling or cut-off text.
- [ ] *Short.* **Realism's pictures (Classic, Full and Max).** The club
      crests (the club ranking, the squad screen), the match pictures and
      a ground's facilities screen should be Realism's, with no
      half-transparent logos or garbling.
- [ ] *Season.* **Club and kit eras (Classic, Full and Max).** A computer
      club's manager should differ from the original game's (a new name,
      and tactics in its squad screen or the match). In a match, a
      computer club's kit should show a sponsor and a kit maker's logo on
      the shirt; a blank sponsor is worth reporting. After a season or so,
      clubs should change to new kits.
- [ ] *Season.* **The third tier at a season's end (Full and Max).**
      Play a season to its end: one club should move each way between
      the second division and the hidden third tier, as on the European
      disc, and the third tier itself should stay hidden.
- [ ] *Season.* **The Easter egg (Full and Max).** Over a few turns on
      the Sponsor screen, Nexxus Drako Gaming should now and then be
      among the offers, with its logo and its name in Latin letters.
      Signed as main sponsor, its logo should show on the kit and on
      your ground's boards in a home match, with no other board changed.
- [ ] *Short.* **For readers of Japanese: the new text.** The katakana
      real names and the third tier's rules text were written by Claude,
      and nobody on the project reads Japanese. Read them for spelling,
      grammar, tone and fit, and say what to change. The rules text is
      listed in LMAST-Reverse's
      [`TESTING.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740/TESTING.md#the-third-tiers-rules-text-in-japanese-in-need-of-a-checker).

## Match bugs from the original game

Any edition, or the original disc, will do: these bugs are in the
original game, and we are looking for their cause. When one happens,
pause and save a state to its own slot straight away, then note the
slot, the match and what was happening.

- **The stuck ball** (the most useful, since it lasts): a player stands
  still with the ball at his feet, or the ball sits dead in open play,
  sometimes for a whole half in quick play. Save the state while it is
  still stuck.
- **The wrong receiver**: on a switch of play from wing to wing, the
  player chosen to receive the ball is from the wrong side of the pitch.
- **The backwards sprint**: a player with the ball in the attacking
  third turns and sprints back towards his own goal.
- **The throw-in out of play**: a throw-in goes to the player just in
  front, who dribbles it straight out of play. Every edition stops this
  since 0.8.0 (seen in career matches): if it still happens, save a
  state.

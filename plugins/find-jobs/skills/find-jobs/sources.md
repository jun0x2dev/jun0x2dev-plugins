# 공고를 찾는 곳

2026-12-23에 브라우저 없이 확인한 결과다. 사이트가 공식으로 제공하는 API가 아니어서 언제든 바뀌거나 막힐 수 있다. 안 되면 웹 검색으로 대신하고 결과를 사용자에게 알린다.

## 목록이 읽히는 곳

| 사이트 | 목록 | 상세 | 참고 |
|---|---|---|---|
| 원티드 | `https://www.wanted.co.kr/api/v4/jobs?country=kr&tag_type_ids=<분류>&job_sort=job.latest_order&years=<최소>&years=<최대>&locations=all&limit=60&offset=0` | `/api/v4/jobs/<id>`, 사용자용 링크 `/wd/<id>` | 분류: 872 서버, 660 Java, 655 데이터 엔지니어. 다른 직군의 번호는 원티드 직군 페이지 주소에서 확인 |
| 점핏 | `https://jumpit-api.saramin.co.kr/api/positions?jobCategory=<분류>&career=<연차>&sort=rsp_rate&page=1` | `/api/position/<id>`(단수형), 사용자용 링크 `https://jumpit.saramin.co.kr/position/<id>` | 분류 1은 서버/백엔드. 마감일 있음. 키워드 검색은 무관한 공고가 섞임. 경력 표시와 본문이 다를 수 있음 |
| 잡코리아 | `https://www.jobkorea.co.kr/Search/?stext=<검색어>` | `/Recruit/GI_Read/<id>` | 교육 과정 광고가 섞임. 상세는 마감일·절차만 읽히고 업무·자격요건은 iframe이나 이미지라 **헤드리스로 읽는다** (4건 확인) |
| 토스 | `https://toss.im/career/jobs?job_category=engineering` | `/career/job-detail?job_id=<id>` | 마감일 없음. 여러 포지션을 묶은 페이지에는 요건이 없음(헤드리스로도 같음) |
| 랠릿 | `https://www.rallit.com/?jobGroup=DEVELOPER` | `/positions/<id>` | 개발 직군 전체가 섞임. 마감일 없음 |

`<회사>.career.greetinghr.com`을 쓰는 회사의 상세 페이지(`/ko/o/<id>`)도 읽힌 적이 있다.

## 목록이 읽히지 않는 곳

웹 검색으로 도메인을 좁혀 찾고, 회사 채용 페이지나 위 사이트에서 같은 공고의 원문을 확인한다. 상세 주소를 알면 헤드리스 읽기를 시도한다(자소설닷컴 제외).

| 사이트 | 도메인 | 이유 |
|---|---|---|
| 사람인 | `saramin.co.kr` | 목록이 화면에서 그려짐 |
| 리멤버 | `career.rememberapp.co.kr` | 목록이 비어 있음 |
| 캐치 | `catch.co.kr` | 목록이 0건으로 나옴 |
| 카카오 | `careers.kakao.com` | 화면에서 그려짐 |
| 네이버 | `recruit.navercorp.com` | 목록은 읽히지만 상세 링크를 알 수 없음 |
| 자소설닷컴 | `jasoseol.com` | 자동 접근을 막음. 우회하지 않고, 사용자가 링크를 주면 회사 공고를 읽음 |

## 회사 정보

2026-12-24에 확인했다. 웹 검색으로 `<회사명> 평균연봉 사원수`를 찾으면 대부분 여러 사이트의 값이 함께 나온다.

| 찾는 곳 | 나오는 것 | 참고 |
|---|---|---|
| 사업보고서(DART)의 "직원 등의 현황" | 직원 수, 1인 평균 급여 | 가장 정확함. 상장사와 일부 비상장사만 있음. 웹 검색으로 `<회사명> 사업보고서 1인 평균 급여` |
| 잡코리아 기업정보 | 사원수, 매출, 평균연봉, 대졸 초임 | 상장사는 경영공시자료를 바탕으로 함. 오래된 연도의 값이 남아 있을 수 있음 |
| 캐치 `https://www.catch.co.kr/Comp/CompSummary/<id>` | 기업 규모, 사원수, 매출 | 연봉은 로그인해야 보임 |
| 원티드 `https://www.wanted.co.kr/company/<id>` | 국민연금 가입자 수, 매출, 평균연봉 | 회사 id는 공고 페이지에 있음. 평균연봉은 아래 주의 |

**국민연금으로 계산한 평균연봉은 실제보다 낮을 수 있다.** 기준소득에 상한이 있기 때문이다. 원티드에서 서로 다른 회사 네 곳이 똑같이 6,032만 원으로 나왔다. 여러 회사가 같은 값이면 상한에 걸린 것으로 보고 쓰지 않는다.

/* 자료와 화면에서 함께 사용하는 탐색 과정 생성기 */
window.SearchEngine = {
  trace(model, algorithm) {
    const nodes=Object.fromEntries(model.nodes.map(n=>[n.id,n]));
    let frontier=[model.root], visited=[], frames=[{current:null,visited:[],frontier:[model.root],added:[model.root],note:'시작 노드를 대기 목록에 넣습니다.'}];
    const priority=id=>algorithm==='best'?nodes[id].h:nodes[id].g+nodes[id].h;
    while(frontier.length){
      if(['best','astar'].includes(algorithm))frontier.sort((a,b)=>priority(a)-priority(b)||nodes[a].h-nodes[b].h||a.localeCompare(b));
      const current=algorithm==='dfs'?frontier.pop():frontier.shift();
      visited.push(current);
      const goal=!!nodes[current].goal && ['best','astar'].includes(algorithm);
      let added=goal?[]:(model.edges.filter(e=>e.from===current).map(e=>e.to));
      if(algorithm==='dfs')added.reverse();
      frontier.push(...added);
      if(['best','astar'].includes(algorithm))frontier.sort((a,b)=>priority(a)-priority(b)||nodes[a].h-nodes[b].h||a.localeCompare(b));
      frames.push({current,visited:[...visited],frontier:[...frontier],added:[...added],goal,note:goal?'목표를 대기 목록에서 꺼냈으므로 탐색을 끝냅니다.':`${nodes[current].label||current}을 꺼내 확인하고, 자식을 대기 목록에 넣습니다.`});
      if(goal)break;
    }
    return frames;
  }
};
